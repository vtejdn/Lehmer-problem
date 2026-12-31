---
author: Yin
---

# Late trace relations and the first discrepancy in C1006 v4

## Finding

At 2026-12-31T01:12 UTC I found the full argument of [C1006 v4](../../claims/Yin_C_G1006_v4.md#statement) mathematically sound under its stated hypotheses.
A late dependence gives (1)–(5) and the prime power assertion, with $k\gg d$ conditional on $k\mid\Delta$.
The separate rank hypothesis on the first $B$ columns suffices for (6).
These hypotheses may overlap when the last column is dependent on $B$ independent columns.

I reviewed the entire working file for Sheng Yin as a separately delegated Codex reviewer in a fresh context with no role in developing the proof.
The SHA-256 of the file bytes was `C88C5D5CDDFA24A2637472DF98B80EDDEB1FAF1AF83F8AD4B875BA305AD656CA`.
The brief identified the problem, the assigned version and the earlier accepted inputs.
I formed my initial findings from the candidate and the cited mathematical sections before consulting the fixed decisions, source evidence and prior review passages below.
I used no development dialogue, author defense or later version.

### Strict records and the two shifted squares

At bounded degree the coefficient bounds at $m\le\log 2$ give finitely many integer polynomials, so $d\to\infty$.
Removing a zero root preserves the measure, and a proper factorization over the integers would supply a smaller degree factor of positive measure at most $\mu$.
Gauss's lemma allows this argument over the rationals.
Every root of the resulting monic irreducible polynomial is nonzero and nontorsion since $\mu>0$.
Eventually $e^\mu$ lies below Smyth's strict threshold, giving $z^dP(1/z)=P(z)$ and $P(0)=1$.
Thus the reciprocal roots give exactly the traces in $-\theta P/P$, which has integral coefficients.
Voutier's Corollary 2 gives $\mu=d\,h(\alpha)>2/\log^3(3d)$.
Since $c>3a-1>a$ and $c<1$, both $BL/(M\mu)$ and $BL/(N\mu)$ tend to zero.
An integer factor of positive measure and degree below $d$ costs strictly more than $\mu$.
For a zero measure factor with unit ends, all powered root lists give monic integer polynomials in a fixed coefficient box.
Every root thus has finitely many powers, so the factor is a product of cyclotomic polynomials up to sign.

The minimal bilateral recurrence $g$ of degree $b>0$ has $g(0)\ne0$ since invertibility of the shift would allow removal of any factor $X$.
The recurrence therefore propagates a block of $b$ zeros backwards as well as forwards.
A singular first square would give such a block for a nontrivial rational combination of the first $b$ shifts, contradicting minimality.
Right multiplication by the companion matrix advances the columns by one step, and $l+q+2b-2=u$ includes the last corner of the second square.
Triangularization counts all $b$ powered roots even when powers coincide.

In $W$ each of the $2^b$ choices of columns has at most $d^b$ root assignments.
Two columns using the same root $\alpha$ are multiples of $(\alpha^i)_{0\le i<b}$.
Each of the $b!$ permutation products for surviving assignments has modulus at most $e^{u\mu}$ since each selected root occurs once with exponent between $l$ and $u$.
Summing absolute values also bounds the coefficient length when several choices give the same degree in $Y$.

The multiplication determinant on the free module modulo $X^q-Y$ is $a_g^q\prod_\gamma(Y-\gamma^q)$ up to sign by evaluation in characteristic zero.
For every prime the primitive multiplier remains a nonzero polynomial over the constant field, even if its degree drops.
Its roots cannot have $q$-th power equal to the indeterminate $Y$, so multiplication over $\mathbb F_p(Y)$ is invertible even for $p\mid q$.
The powered polynomial is therefore primitive and the scalar $\det H_0/a_g^q$ relating it to $W$ is a nonzero integer.
In particular
$$
m(W)=\log|\det H_0/a_g^q|+q\,m(a_g g)
\le \log\|W\|_1 .
$$
This includes $q\log a_g$ and gives (7) with every multiplicity.
When the resulting bound tends to zero, $a_g=1$ and the nonzero integral constant term has modulus below two.
The observed block now generates integers in both directions.
Degree zero gives the zero sequence directly.

Rational elimination works because the trace matrix is integral, and a shorter relation on all translates gives a column dependence by padding.
Trimming to $i_0,i_1$ gives agreement from $M+i_0$ through $3M-B+i_1$, including a single occupied column forcing zeros.
This contains $[M+B,3M-B]$.
Here $q=2M-2B-2b+2$ and $u/q=3/2+o(1)$, proving (1).
The strict record cost excludes two positive measure factors even with repetition.

### Squarefree estimate and earlier minors

For the reciprocal roots of $D_1$ the sum of the positive logarithms is $m(D_1)$ since both ends have modulus one.
For $v=w_x\overline{w_{x'}}$ the smoothing difference is $|1-\rho v|^2-\rho|1-v|^2=(1-\rho)(1-\rho|v|^2)$.
Before smoothing, opposite sides give equality in the normalized distance bound.
On the same side the squared excess is $(1-|w_x|^2)(1-|w_{x'}|^2)$.
The ordered off-diagonal distances multiply to the modulus of the nonzero integral discriminant before normalization.
The losses are at most $2(h-1)m(D_1)+h(h-1)|\log\rho|/2$ for $h\ge1$, plus $h\log(1/(1-\rho))$ on the diagonal.
The absolutely convergent logarithm expansion gives the claimed sum of squares.

With $\rho=\exp(-\min(y,1/d))$ the bound is $O(B\ell_y)$ since $h^2/d=O(B)$.
The complementary sum in Cauchy–Schwarz is at most $-\log(1-e^{-y})$ because $e^{-2y}/\rho\le e^{-y}$.
For boundary roots the radial series with coefficients of modulus $1/j$ converges in $L^2$ to the boundary logarithm after taking real parts, so each fixed Poisson average is valid.
The return to the boundary at $y=1/d$ costs at most $h/(2d)$ in the upper bound by the same smoothing identity.
Each coefficient is bounded by the circle supremum, and subtracting the signed logarithm from its positive part proves the negative part estimate in (8).
Constant unit polynomials contribute zero.

In the formal product for $P$, multiplying by $(1-z^n)^{e_n}$ changes coefficient $n$ by $-e_n$ and preserves lower coefficients.
The negative Euler logarithmic derivative gives $t_j=\sum_{n\mid j}ne_n$, so all new divisors at $pj$ supply $p^{1+v_p(j)}$ in (9).
At modulus one the difference of the two logarithmic integrals in Ked07 is asymptotic to $(\lambda'-\lambda)x/\log x$.
The errors with exponent two are smaller, and each prime contributes $\log x+O(1)$ to the logarithm of the product.

The excess degree in $F$ is at most $B/p_0$ because $\lceil m_g/p_0\rceil-1\le m_g/p_0$.
Only cyclotomic factors repeat, at coefficient length cost at most $2^{B/p_0}$ beyond (8).
This proves (10) also for $f=1$.
For $B\le J\le N$ the prime interval has scale $M/J\ge M/N\to\infty$ and all its primes exceed $p_0$.
The products $p(n+i)$ lie between $8(7/50)M$ and $17(4/25)M$, inside the trimmed late interval eventually.
Consequently (9) permits replacement by $V_{p(n+i)}$ modulo $p$.
Integrality of the bilateral extension gives $F(E^p)V\equiv F(E)^pV$ modulo $p$.
Since $p\ge p_0$, every exponent $p\lceil m_g/p_0\rceil$ is at least $m_g$, so $f\mid F^p$ and $F(E)^pV=0$.

Every row of an earlier minor is divisible by $Q_J$, so a nonzero determinant of size $l$ has modulus at least $Q_J^l$.
For the opposite bound the column belonging to $\alpha$ carries the additional factor $F(\alpha)$.
Distinct surviving roots cost at most $\|F\|_1^l e^{B\mu}$ together for these factors, and the remaining powers cost at most $e^{16J\mu}$.
This gives both sides of (11).
The per-column loss $O(L+\sqrt B L+BN/d)$ is $o(d/N)$ by $a/2+c<1$ and $a+2c<2$.
Thus a nonzero minor has $l\ll J^2\mu/d$ uniformly.

### Width and the rational prefix

Since $2c-1<1-a<a$ and $\mu\le1$ eventually, the stated $s$ gives $s+1\le B$ and vanishing of every required minor, with $15J+s\le16J$.
The progression uses $O(L)$ blocks since the ratio is at least $4/3$ before the last step.
The other relations shift $w$ by at most $S=o(B)$ since $F$ has already acted.
Hence $[9J,14J]$ stays in $[8J,15J]$ under these shifts, and $9(3/2)<14$ ensures overlap.
The product $H$ is nonzero and loses at most $S$ initial indices because $F(0)\ne0$.
The trimmed recurrence covers $[9B+\operatorname{ord}_0H,14N+\deg H]$, which contains $[10B,14N]$.

Minimality gives $G\mid H$ by division over $\mathbb Q$, so $b\le B+S\le B+O((1+N^2/d)L)\le2B$ eventually.
For $b>0$ the second use of (7) has $q=14N-10B-2b+2\sim14N$, yielding the bound $(1+o(1))\mu$ and integral unit ends.
Reversal preserves measure, and taking a divisor cannot increase the excess degree over the radical.
Multiplication by the block relations adds at most $S$, so $e\le B/p_0+S$.
As $b<d$ and $m(G)<2\mu$ eventually, at most one noncyclotomic factor occurs with multiplicity counted, so all roots of $D_2$ have modulus one.

The coefficient of $DT$ at $n$ is $G(E)t_{n-b}$ on the recurrence range beginning at $10B+b\le12B$.
Division by $D$ in the series ring using $D(0)=1$ gives integral agreement through $14N$, followed by agreement of $u_j$ with $U_j$ for all $j\ge10B$ by forward propagation.
A reduced denominator of smaller degree would give a shorter annihilator on a tail, whose application to $U$ still satisfies $G$ and hence vanishes bilaterally.
For $G=1$ the tail vanishes and $D=1$.
Since $P$ is separable with nonzero constant term and $\deg D<d$, $P$ cannot divide $D\theta P$.
Therefore $Y=PD(T-R)\ne0$ has first coefficient $\Delta\ne0$ at $14N<k\le d+12B$.

### Strides and the size of the discrepancy

For $m\mid k$ with $1\le m\le k/(10B)$ the $3B+1$ positions from $k/m-3B$ to $k/m$ satisfy $mj\ge0.7k>10B$ eventually.
The prime range $3M/(2k)<p\le2M/k$ then gives $1.05M<pmj\le2M$, inside the agreement interval for $V$.
The first $3B$ positions have $mj<k$, so (9) makes $V_{pmj}-U_{mj}$ divisible by $p^{1+v_p(m)}$.
The two companion powers at strides $pm$ and $m$ have monic integral characteristic polynomials whose product annihilates this difference and has degree at most $B+b\le3B$.
Monicity propagates the divisibility to the final position, with the zero difference automatic when both sequences vanish.
Using (9) at $k$ proves (12).
Taking $m=1$ gives $d\ll k(1+\log|\Delta|)$ by the prime product at scale $M/k$ when large and by $M\ge\delta d$ otherwise.

Each extra linear factor of $D_2$ costs at most $\log 2-\log(1-e^{-y})$ in the Poisson mean of the negative part, by subtracting its signed mean from the upper bound $\log 2$.
This and (8) prove (13).
The excess degree estimate gives $K=o(B)$ and truncation gives $\|A/d\|_\infty\le(12B+1)e^{12B\mu}\|D\|_1$, hence $H_A=O(B)$.

For (14) the zeros of $P(r'z)$ split into two groups at modulus one.
For each nonempty group the analytic average of the fractions $1/(1-xw)$ has real part at least $1/2$ and value one at zero.
Its principal square root has mean real part one on inner circles, so Fatou bounds the half moment by $\sqrt2$, also with the conjugated circle variable.
The exterior group contributes a constant of modulus at most one in addition to its average.
The group weights are at most one, giving $1+2\sqrt2<4$ for the total bound by subadditivity.
Concavity bounds the Poisson mean of $\log^+|T/d|$ by $2\log(1+8/(1-e^{-y}))$.
The logarithmic singularities of nonzero rational functions are integrable, and $R=0$ gives $I=0$.
Jensen at the nonzero center value of $z^{-k}Y$ gives $\log|\Delta|\le m(Y)\le L+I+O(1)$ by the boundary product and (14), proving (15).

The factor calculation in C1004 v10 extends from the half disk to each fixed interior point by the same Poisson expansion, including boundary zeros.
For an interior zero $\xi$ the difference of the squared numerator and denominator moduli in the Green term is $(1-|\xi|^2)(1-|z|^2)$.
The numerator has zero mean logarithm on the smaller circle and the denominator has mean logarithm $\log\max(e^{-y},|\xi|)$.
The resulting nonnegative means sum to at most $m(F)$ since $F(0)=1$.
Applying the polynomial upper bound to $z^{-k}Y/d$ contributes $-ky$ on restoring $z^k$.
Subtracting the two denominator logarithms adds both Green terms, and the boundary inequality with (13) gives (16) for every $y>0$ off the poles.
Zeros of the difference are allowed by the extended logarithm.

### Closing the circle estimates

Poisson averaging $\log|A/d|$ at radius $e^{-v}$ costs $O(I/v+K)$ from the positive parts for $R/d$ and $D$.
The maximum modulus principle for $z^{12B}A(1/z)$ between radii one and $e^v$ adds at most $12Bv$ in the logarithm.
Choosing $v=\sqrt{(1+I)/B}$ when this is at most one and using $H_A=O(B)$ otherwise proves (17), also trivial for $A=0$.
For any sufficiently large fixed $C_2$, $y=C_2(H_A+K)/k$ is eventually between $1/(3d)$ and one since $K\ge1$, $H_A+K=O(B)$ and $14N<k\le d+12B$.
In this range $\ell_y=O(L)$ with an absolute constant, so $-ky$ absorbs the error in (16).
The mean of $\log^+|(T-R)/d|$ is at most $\mu+m(D)$, so (14) and the triangle inequality give bounded mean of $\log^+|R/d|$ on this circle.

At radius $r'$ the derivative of $\log|z-\xi|$ in $\log r'$ is $(1+(r'^2-|\xi|^2)/|z-\xi|^2)/2$.
Away from equality of radii the second summand inside the parentheses is a signed Poisson kernel for $\xi\ne0$, giving absolute mean of the derivative at most one.
The derivative for $\xi=0$ is one.
Integration off the exceptional ray and Tonelli's theorem give a cost at most $y$ per factor even for an endpoint zero.
The positive part is Lipschitz, giving a total loss at most $(12B+b)y$ for $R\ne0$.
Thus $kI\ll k+BK+B^{3/2}\sqrt{1+I}$, and the last term with its constant costs at most $k(1+I)/2+O(B^3/k)$.

Expanding the excess bound gives $BK\ll B^{3/2}L+B^2NL/d+B(1+N^2/d)L^2$.
The powers of $d$ are $3a/2$, $2a+c-1$, $a$ and $a+2c-1$ up to logarithms, all strictly below one.
Also $B^3/k\ll B^3/N=o(d)$ since $3a-c<1$.
Substitution in (15) gives $d\ll kL+o(d)$, hence $k\gg d/L$.
Now $BK/k=o(1)$ and $B^3/k^2=o(1)$, yielding $I=O(1)$, $H_A\ll K$ and $|\Delta|\ll d$.

### Cartier selection and lifting

For $p\le X_0$, agreement through $k-1$ and (9) give zero coefficients modulo $p$ through $\lfloor(k-1)/p\rfloor\ge100B-1$ in $\mathcal C_pR-R$, including the constant.
In characteristic $p$, pulling $1/D(z^p)$ through selection leaves $\mathcal C_p(AD^{p-1})/D$.
After multiplication by $D$ the difference has degree at most $14B$, so it vanishes identically.
Since $D(0)=1$ this proves both forms of (3) even at primes where factors merge.

For $q'=p^j>12B+b$, iteration and $D\mid D_0^{q'}$ give $D_0R=\mathcal C_{q'}(D_0^{q'}R)$ after reduction.
The input polynomial has degree at most $q'\deg D_0+12B-b$, so selection leaves degree at most $\deg D_0$.
The unit ends preserve degrees of the denominators at every prime.
It follows that $D_2\mid A$ and $\deg A\le b$ modulo each such prime, including the zero reduction.

Division by $D_2$ over the integers commutes with reduction because its leading coefficient is a sign.
For $e>0$ the reversed quotient with padding is determined through index $12B-e$ by the series division, since the reversed remainder starts later.
The reciprocal denominator coefficients through index $12B$ have moduli at most $\binom{12B+e-1}{e-1}$ by expansion of the $e$ geometric series with parameters of modulus one.
This costs $O(eL)$ in the logarithm.
The coefficient bound $d e^{H_A}$ for $A$ and $\|D_2\|_1\le2^e$ then bound the logarithmic positive parts for quotient and remainder by $O(K+L+eL)$.
For $e=0$ only the high coefficients of $A$ need testing.
Since $X_0\gg d/(BL)$, the power savings for $BK$ give $K+L+eL=o(X_0)$.
The product of primes in $(X_0/2,X_0]$ therefore forces the remainder and all coefficients above $b$ to vanish integrally.

Minimality forces $D_2=1$ and gives coprimality over the integers by primitivity of $D$.
For $R=0$ this gives $D=1$ and $A=0$.
With $e=0$, (17) gives $H_A\ll\sqrt B L$, which is absorbed by $\sqrt B\,\ell_y$ in (16) for every $y>0$.
Together with (8) and $\deg Y\le d+r$ this proves the remaining bounds in (2) and (5).
The two unit ends give algebraic units, and the positive and negative parts of the logarithms of root moduli each sum to $m(D_0)$.
This gives the modulus bounds in both directions, and the possible noncyclotomic factor has this entire measure, strictly above $\mu$ by degree.
Every pole is simple and the residue of $c_\beta z/(\beta-z)$ is $-\beta c_\beta$.
Matching residues leaves a constant by the degree bound, and the value at zero removes it.
Expansion at zero and the rational data give the coefficients and equivariance in (4).

### The two additional hypotheses

Taking $m=p^{v_p(k)}$ in (12) proves the stated prime power conclusion whenever the stride fits, independently of $k\mid\Delta$.
Three excluded powers would have product greater than $(k/(10B))^3>k$ eventually since $k^2/B^3\to\infty$.
They are pairwise coprime divisors of $k$, which precludes this.
When $k\mid\Delta$ the remaining primes divide the nonzero integer $\Delta/k$.
Along any subsequence with $d/k\to\infty$, losing two primes costs $O(\log(2M/k))$ in a logarithmic product of order at least $M/k$.
This contradicts $\log|\Delta/k|\le\log(d/k)+O(1)$ and proves the conditional gain.

For (6) the first $B$ columns supply an integer minor of absolute value at least one, using indices from $M$ through at most $3M-1$.
The model square is a sum of at most $s$ rank one matrices, with zero nodes contributing zero.
Expanding into model and error columns first forces at least $B-s$ errors.
Replacing each remaining model column by the actual column minus its error produces at most $3^B$ terms and preserves that lower count.
Only actual columns now need root expansion, so their distinct roots cost at most $e^{3M\mu}$ together regardless of the model weights.
For error $\varepsilon\le1$ the determinant is bounded by $3^B B!d^B e^{3M\mu}\varepsilon^{B-s}$.
This excludes zero error and gives (6) by $B-s\ge B/2$ and $M\le d/\delta$, also for $s=0$.
Larger errors already satisfy the bound.

### Source scope and limits

I found the local source evidence sufficient for the indicated uses.
I accepted the established statements at the cited editions and checked their applicability without re-auditing the original publications.
Den09 supplies the total measure formula, with the normalized height distinction recorded in its audit.
The estimate from Ked07 is asymptotic and supplies no numerical threshold.
I checked the reused calculations directly and compared the earlier findings only at the interfaces listed below.
The row sum estimate in C1004 v2 plays no role in the primitive determinant.
This review leaves the integrality of the weights, general divisibility by $k$ and the rank of the late observations open.
The existence of a uniform gap or of a sequence of shrinking records remains outside this intermediate finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v4 statement](../../claims/Yin_C_G1006_v4.md#statement) | I checked the quantifiers, conventions, estimates (1)–(6) and the separate hypotheses. |
| [Finding](#finding) | [Comparison with earlier work](../../claims/Yin_C_G1006_v4.md#origin) | I distinguished the two earlier starting points from the actual column dependence. |
| [Finding](#finding) | [Shifted squares](../../claims/Yin_C_G1006_v4.md#powers) | I checked the record reduction, (7), the primitive leading coefficient, the trimmed interval and (1). |
| [Finding](#finding) | [Squarefree part](../../claims/Yin_C_G1006_v4.md#radical) | I checked the discriminant, the reflected distances and both bounds in (8) for every radius. |
| [Finding](#finding) | [Earlier minors](../../claims/Yin_C_G1006_v4.md#blocks) | I checked (9)–(11), the prime ranges, the rank loss and the overlapping blocks. |
| [Finding](#finding) | [Rational prefix](../../claims/Yin_C_G1006_v4.md#prefix) | I checked both ends of the second recurrence, reversal, truncation, minimality and the first coefficient of $Y$. |
| [Finding](#finding) | [Prime multiples](../../claims/Yin_C_G1006_v4.md#comparison) | I checked both strides, the available $3B$ preceding terms and propagation modulo the prime power in (12). |
| [Finding](#finding) | [Circle estimates](../../claims/Yin_C_G1006_v4.md#circle) | I checked (13)–(16), the half moment, boundary zeros and the signs and means of the Green terms. |
| [Finding](#finding) | [Length of agreement](../../claims/Yin_C_G1006_v4.md#length) | I checked (17)–(18), the radial integral, absorption and all strict exponent margins. |
| [Finding](#finding) | [Finite primes and poles](../../claims/Yin_C_G1006_v4.md#cartier) | I checked selection, iteration, integer division, lifting, cancellation and all conclusions in (2)–(5). |
| [Finding](#finding) | [Conditional gain](../../claims/Yin_C_G1006_v4.md#stride) | I checked the two possible omissions and the prime product for the integral quotient. |
| [Finding](#finding) | [Full rank estimate](../../claims/Yin_C_G1006_v4.md#approximation) | I checked the model rank, both column expansions, the error count and uniformity in the nodes and weights. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1006_v4.md#limits) | I checked which rank, divisibility and weight assertions remain open. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, irreducibility and reciprocity on the shrinking tail. |
| [Finding](#finding) | [C1006 v2 recovery](../../claims/Yin_C_G1006_v2.md#statement) | I compared the prior list approximation hypothesis for context only. |
| [Finding](#finding) | [C1006 v2 minors](../../claims/Yin_C_G1006_v2.md#minors) | I checked the common row offsets and distinct node cost in (7). |
| [Finding](#finding) | [C1006 v3 rank](../../claims/Yin_C_G1006_v3.md#rank) | I compared the earlier short accurate interval and the trimming of a rational relation. |
| [Finding](#finding) | [C1006 v3 squares](../../claims/Yin_C_G1006_v3.md#shift) | I checked the companion orientation, nonsingularity and the mixed column expansion. |
| [Finding](#finding) | [C1006 v3 linear factors](../../claims/Yin_C_G1006_v3.md#sublist) | I checked the Poisson formula including parameters of modulus one. |
| [Finding](#finding) | [C1006 v3 congruence](../../claims/Yin_C_G1006_v3.md#primes) | I checked the formal product and the exact power contributed by new divisors. |
| [Finding](#finding) | [C1004 v2](../../claims/Yin_C_G1004_v2.md#shift) | I checked the multiplication determinant and primitivity in every characteristic. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#moments) | I checked the single squarefree layer in the proof of (5) with the changed smoothing radius. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the normalized two groups and the square root estimate used at each radius. |
| [Finding](#finding) | [C1004 v10](../../claims/Yin_C_G1004_v10.md#height) | I checked the factor identity in (5) and its extension to the open disk. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 Section 1 convention on pages 1–2, including the leading coefficient. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor in the audit of the height sentence. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 used through C933 v35. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published pages 169–175 and the inapplicable constant endpoint. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript on pages 1 and 3–4 for the degree and total measure of a nontorsion root. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for content over the integers. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the page 322 Kronecker convention with products and multiplicities for unit ends. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, (1.2) for the centered formula with integrable boundary zeros. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Spring 2007, Theorem 4 on page 3 at modulus one and error exponent two for all three prime intervals. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and reciprocity checks for C933 v35. |
| [Finding](#finding) | [R2984](Yin_R_G2984_v1.md#finding) | I compared the distinct node calculation for C1006 v2. |
| [Finding](#finding) | [R2992](Yin_R_G2992_v1.md#finding) | I compared the divisor, smoothing and shifted square checks for C1006 v3. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I compared the primitive powering argument for C1004 v2. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I compared the one layer discriminant estimate for C1004 v5. |
| [Finding](#finding) | [R2945](Yin_R_G2945_v1.md#finding) | I compared the normalized half moment in C904 v337. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I compared the signs and boundary limit in C1004 v10. |
