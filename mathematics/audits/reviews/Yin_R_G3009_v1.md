---
author: Yin
---

# Cyclotomic power sums and the volume of a reduced denominator

## Finding

At 2026-12-31T01:42 UTC I found no mathematical gap in the full argument of [C1004 v22](../../claims/Yin_C_G1004_v22.md#statement) for its stated intermediate conclusions.
I checked the entire working file with SHA-256 `B646C6CF499CD0589B82F41CE9AB6A5196B1D9CCCFCBBCB7EEC957CBBC89BAD5`, including the two examples and the finite recurrence test.
Sheng Yin is the human record author.
I acted as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed target, the points to challenge and the adoption status of earlier inputs.
I formed my initial findings from the candidate and the mathematical bodies of the cited claims with assessment sections withheld.
I then compared the relevant fixed decisions, the local source evidence and the applicable parts of R3001.
I received no proof development dialogue, defense or earlier verdict on this candidate.

### Finite agreement and the two primes

Summing over all roots of each divisor order and applying inclusion and exclusion gives $c_m(j)=\sum_{\ell\mid(m,j)}\ell\mu(m/\ell)$, including $c_1(j)=1$.
For $a\ge1$ the only divisors of $p^a$ with nonzero Möbius weight are $p^a$ and $p^{a-1}$.
With $b=\min(a,v_p(k))<a$, powering multiplies $c_{p^{a-b}}(j)$ by $p^b$, and for $b=a$ it gives $\varphi(p^a)$.
Multiplicativity over coprime orders gives the totient ratio in the candidate and preserves constant coefficients on complete primitive classes even when several classes merge.
A periodic mask of period $l$ multiplies the number of frequencies by at most $l$ and cannot mix torsion with nontorsion.
For $s$ distinct nonzero bases, $s$ consecutive samples have an invertible matrix since the starting powers scale the columns of a Vandermonde matrix by nonzero factors.
If a sum with only nontorsion bases is invariant under powering by $p>1$, uniqueness forces its support into its own powered image.
Equality of the finite sets would permute the bases and force every base to be a root of unity.

If $r=0$ then $v=0$, and for an empty set of orders $N\ge r$ forces $t=0$ by uniqueness.
Each $m/\operatorname{rad}(m)$ divides every index supporting its own term.
For their gcd $h$, multiplication by $1-\xi^j$ with $\xi$ primitive of order $h$ kills the first $N$ samples of $t$.
The bound $N\ge2r$ gives the identity everywhere, so each orbit under multiplication by $\xi$ is full and has equal weights.
The map $\lambda\mapsto\lambda^h$ separates the orbits and multiplies each common weight by $h$ in the restricted sum.
Thus the shortened count is exactly $r/h$, a nontorsion orbit survives if present, and $\lfloor N/h\rfloor\ge C_K(r/h)$.
Each order retains every prime divisor under division by $h$, so $c_m(hj)=h c_{m/h}(j)$ and the new common divisor is one.

The $3^K+1$ primes give a repeated truncated valuation vector.
At least one order lies outside $H$ since $p^2$ cannot divide every shortened order.
Every term in $H$ vanishes at all indices tested in (10), and an order $pq l$ in the other part gives differences $-p c_l(j)$ and $-q c_l(j)$ before weighting on the coprime indices.
For the three masked differences the required original lengths are at most $2p^2qr$, $2q^2pr$ and $3pq^2r$ respectively.
Each is at most $3B_K^3r$, so the floors in the three sample counts suffice.
Separating nontorsion terms and applying powering invariance to $\mathbf1_{q\nmid j}v_{pj}$ and $\mathbf1_{p\nmid j}v_{qj}$ leaves $(p-q)v_j=0$ at the coprime indices.
This accounts for all indices outside $pq\mathbb Z$.

The test sequence $2^j\mathbf1_{pq\mid j}$ satisfies all three identities in (10) and has a nonzero restriction to the multiples of $pq$.
I therefore checked the recovery in (12) separately.
For $k$ prime to $pq$ through $\lfloor N/p\rfloor$, the values $T_k,T_{pk}$ give $U_k+W_k,U_k-(p-1)W_k$.
The two replacements for each complete class in $T$ use only the primitive bases of its part $l$ prime to $pq$.
Their joint support has size at most $r$ because $\varphi(l)\le\varphi(p^a q^b l)$.
The difference divided by $p$ recovers $W_k$ and subtraction recovers $U_k$.
Removing all factors of $p,q$ from any $j\le\lfloor N/(pq)\rfloor$ gives such a $k$, and the four sequences $U,W,U',W'$ are invariant under these removals.
This determines the whole low order contribution at $pqj$ even when $p$ or $q$ divides $j$.
The remaining orders contribute $pq\,a_m c_{m/(pq)}(j)$ each.
There are at most $K-1$ of them, the left side has at most $3r$ frequencies with complete torsion classes, and $\lfloor N/(pq)\rfloor\ge3C_{K-1}r$.
Induction kills the sequence $v_{pqj}$, which suffices together with (11) even if some powered bases cancel.

### Squarefree orders and signed multiplicities

For $v\ne0$ we have $r>0$.
When the right side of (4) is positive and $L>1$, $\lfloor N/L^2\rfloor>\tau(L)r\ge2r$ gives $N\ge2rp^2$ for every $p\mid L$.
Thus $t_{p^2j}-t_{pj}$ has at least $2r$ consecutive zero samples, and the nontorsion restriction $v_{pj}$ vanishes by powering invariance.
The nonpositive bound is automatic, and $L=1$ requires no vanishing test.

Within a fixed class $u$, the distinct orders $m/u$ are coprime to $L$ and their primitive classes are disjoint.
The exact count before restricting the progression is $\sum_m\varphi(m/u)=D_u(L)/\varphi(u)$ over this class.
The $2\times 2$ matrix for each prime has determinant $p$ and inverse first column $((p-1)/p,-1/p)^{\mathsf T}$.
Consequently the tensor product has full rank $\tau(L)$ and every $\gamma_{u1}$ is nonzero, including the empty product.
All rows of (13) use indices at most $N$ since $w\le L$.
Choose $j_0\ge1$ with $v_{j_0}\ne0$ and let $1\le a\le L$ represent its residue modulo $L$.
Since $(j_0,L)=1$, the progression $a+Li$ lies entirely in the coprime indices.
On this progression the residual of (14) has a surviving nontorsion part and at most $D_u(L)/\varphi(u)+\tau(L)r$ frequencies, counting $T_j+v_j$ together at $w=1$.
Restriction can merge bases, which only lowers this upper bound.
The first $\lfloor N/L^2\rfloor$ indices starting at $i=0$ have $a+Li\le\lfloor N/L\rfloor$.
The number of these zeros must be strictly less than the frequency bound by uniqueness, yielding (4).
For $L=1$ the same argument compares all $N$ samples with the single class.

The operator $z\,d/dz$ preserves the ideal $(z^n)$, so the logarithmic derivative of $PD/A$ gives the signed sums through exactly the guaranteed range $1\le j\le n-1$.
Combining repeated inverse roots costs at most $\deg A+\deg D+s(Q)$ bases.
Cyclotomic irreducibility gives the required complete torsion classes after cancellation.
Every divisor of the content of $D$ divides all coefficients of $A$ because $\deg A<n$.
Joint primitivity therefore forces $D$ to be primitive.
With only torsion roots it is a signed product of monic cyclotomic polynomials, including the unit case.
A nontorsion root of $D$ has a strictly negative weight at its inverse because $A$ is coprime to $D$ and $Q$ can only decrease this weight.
This proves both polynomial applications, including replacement of $r$ by the larger bound in (4) and the eventual conclusion in (2) for fixed $K$.

### Arbitrary input measure and the volume of shifts

For $X=PD$, the inequalities $d\le\deg X\le2d$ and $n\ge(\delta/2)\deg X$ allow the initial block bound of v20 at degree $\deg X$.
Choosing $c_\delta$ at most the cutoff for $\delta/2$ gives (15) by additivity, also when $A$ is constant.
Since $\deg A\le\delta d/2<d$, the quotient $B=(X-A)/z^n$ is integral and nonzero.
Primitivity of $D$ gives $\operatorname{cont}(X)=\operatorname{cont}(P)$ up to sign, and $\gcd(D,A)=1$ over $\mathbb Q$ leaves the same common polynomial factors with their multiplicities.
Thus $G=\gcd(P,A)$ including content is a gcd of $X,A$ in $\mathbb Z[z]$.
Its primitive part divides $B$ since $G(0)\ne0$, and its content divides the content of $B$ since multiplication by $z^n$ preserves content.
Gauss's lemma gives $B_0=B/G$ integral.
In particular $X_0=(P/G)D$ retains the full integral divisor $V$.

The pair $X_0,A_0$ is coprime over $\mathbb Q$, has equal nonzero constant terms and satisfies $n\le N_0\le2d$ and $g=n-\deg A_0\ge\delta d/2$.
The common logarithmic norm is smooth on the circle, and its parameter $1+m(X_0)+m(A_0)=\mathcal T-2m(G)$ lies between one and $\mathcal T$.
The proof of (10) in v20 uses the upper degree parameter with $K=1$ here, the proportional agreement and a nonzero integral resultant.
These hold with the original $d$, giving $\bar F\ll_\delta\mathcal T$ and $\mathcal D(F)\ll_\delta d\mathcal T$ even for large input measure.

At every root $x$ of $V$ one has $x^nB_0(x)=-A_0(x)\ne0$.
For $|x|>1$ the combination $\log|B_0(x)|+g\log|x|$ equals $\log|A_0(x)|-(\deg A_0)\log|x|$, giving the reflected evaluation.
For $|x|\le1$ the boundary bound $|B_0|\le\sqrt2\exp F$ applies, and smoothing costs at most $N_0/(2d)$ per root in both cases.
In the determinant argument of v20 the integral quotient $X_0/V$ yields representatives of $z^jB_0$ of degree below $e$ for $0\le j<e$.
Their determinant is $\prod_{V(x)=0}B_0(x)$ with multiplicities, since multiplication is triangular on each local factor.
The reversed columns vanish modulo $(t^g,t^e V(1/t))$.
The quotient has order $|\operatorname{lc}V|^g$ by triangularity modulo $t^g$.
Primitivity makes its reduction at each prime spanned by the first $e$ powers of $t$, since the first surviving coefficient has index at most $e$.
These powers thus surject integrally by finiteness of the cokernel.
This gives the required index divisor and contributes $g\log|\operatorname{lc}V|$ to the lower bound.
For a unit the empty product gives the same conclusion.

The transport calculation for $d$ columns uses the half logarithm of the Gram determinant.
Concavity of the logarithmic chord kernel makes the correction from the negative squared exponential sum nonnegative after averaging at fixed angular difference.
The smooth density $1-(2t/d)\Lambda_{\exp(-1/d)}F$ has mean one and is at least $1-tN_0/d\ge1/2$ for $0<t\le1/4$.
The reflected Fourier identity gives the linear term $t(\Sigma_V F-e\bar F)$, while both the kernel and Jacobian costs are bounded by $Ct^2\mathcal D(F)$ in total.
Eliminating the same $\Sigma_V F$ now gives (16) with a constant depending only on $\delta$.
In (15) the decomposition $m(D)=m(D/V)+m(V)$ leaves $m(P)$ explicit.
Choosing $t$ small in terms of $\delta$ and then decreasing $c_\delta$ bounds the coefficient of $\mathcal T$ from $t+e/d$ by $1/2$ after substitution.
This proves (5) without any irreducibility, primitivity or measure restriction on $P$.

Reflection of the factors of $V$ preserves the entire boundary weight and gives $|E(0)|=\exp m(V)$, including when a zero root reduces the degree of $E$.
With zero padding, factoring the invertible triangular block $B$ out of $B^*B+C^*C$ cancels $d\,m(V)$ exactly in (17).
The correction has rank at most $\min(e,d)$ and is positive semidefinite even with circle zeros.
In their absence $1/E$ is analytic on a disk of radius greater than one.
Truncation after multiplication by $1/E$ has norm at most $1/\min|V|$, and projection onto the last rows after multiplication by $E$ has norm at most $\max|V|$ by circle orthogonality.
Thus each nonzero eigenvalue of the correction is at most $\kappa(V)^2$, giving (6) also for $e=0$.

### Vanishing on prime multiples and the recurrence test

For $y=az^h$ and $l\mid L$, summing over $u=lv$ gives exponent $b\mu(l)(L/l)\prod_{p\mid L/l}(1-1/p)=b\mu(l)\varphi(L/l)$.
The factor for order one is $1-y$.
The distinct orders remain disjoint after substitution, and both products have constant term one, so the pair is reduced over the integers.
Toggling one prime pairs the signs, and each order contributes $bh\varphi(L)$ to its side by squarefreeness.
The resulting degrees are $bhs$, and the root radius $a^{-1/h}$ with constant term one yields $m(D)=bs\log a$.
The contribution of the factor indexed by $u$ to $-\theta R/R$ is $bhL\mu(u)\sum_{i\ge1}a^{ui}z^{hui}$.
The coefficient at $hk$ therefore contains the divisor sum of $\mu$ over $(k,L)$, and $(h,L)=1$ gives vanishing at every specified prime multiple.
For fixed $a$, arbitrarily large $h$ coprime to $L$ are available, so the pole radii can approach one.

There are $bs$ denominator factors counted linearly in $y$, each of modulus between $a-1$ and $a+1$ on $|z|=1$.
Thus $\log\kappa(D)\le bs\log 3\le(\log 3/\log 2)m(D)$ uniformly in all parameters.
The rank bound uses the degree $bhs$ in $z$ and gives $J_d(D)\ll bhs(1+m(D))$.
Since $D$ is primitive, (5) applies with $V=D$ once $bhs/d$ is small enough.
Absorbing the resulting $O_\delta(bhs/d)m(D)$ proves the stated necessary bound for actual agreement.

For $L=6$ and $b=h=1$, the signed exponents are $2,-2,-1,1$ in divisor order $1,2,3,6$.
I obtain $(1-y)^2(1-y+y^2)=1-3y+4y^2-3y^3+y^4$ and the denominator by replacing $y$ with $-y$.
Substitution of $y=2z$ gives both displayed coefficient lists and $m(D)=\log 16$.
Since $c_6=c_2c_3$, the signed factor is $(1-c_2(j))(2-c_3(j))$.
The two factors equal $2\mathbf1_{2\nmid j}$ and $3\mathbf1_{3\nmid j}$ respectively, verifying the coefficient for every $j$.

The example from v21 has $\deg P=(p-1)(q-1)$ and a denominator of degree $p+q-1=o(\deg P)$ with measure zero as both primes grow.
For fixed $L$ the sum of the leading terms in (4) is $N/L$, with possible overlap across different $L$.
For a recurrence polynomial of degree $k\le r$ and $N\ge2r$, the $N-k\ge r$ samples force every $b_\lambda f(\lambda)$ to vanish.
The monic product of the distinct linear factors is therefore the unique shortest polynomial, including the empty product.
For $Q=1$ the reduced pair supplies precisely the distinct inverse roots with nonzero signed weights, and their set is closed under rational conjugacy.
Taking a smaller fixed proportion if needed keeps the sample interval inside $1,\ldots,n-1$.
The recurrence condition alone leaves the required roots, multiplicities, degrees and denominator growth to be established.

### Evidence and limits

I checked the cited Ramanujan identity in C345 v140 and the example in C1004 v21 directly.
I compared the selected decisions of the three input claims and the applicable bindings and estimates in [R3001](Yin_R_G3001_v1.md#finding) after my initial mathematical checks.
The v20 text before its assessment history, with LF line endings and one final newline, reproduces the working digest recorded there.
I used the initial block estimate and checked the hypotheses in the proofs of the two evaluation bounds anew for the divided pair.
The original denominator statement in v20 assumes a primitive irreducible input of measure at most one.

I found the direct source evidence adequate for these uses.
Den09 U001 records the total natural logarithm with the leading coefficient in Section 1 of the preprint.
Bel17 U001 records the factorization on page 3, integrality in Theorem 7 and the irreducibility statement on pages 6–7.
I accept irreducibility over $\mathbb Q$ at statement level, with its original proof outside the recorded inspection.
The Hun74 record covers the content identity in Lemma III.6.11 on pages 162–163 over a unique factorization domain, applied here to $\mathbb Z$.
I used the local inspections without rereading the external originals.
The result leaves open growing sets of orders and general denominators without a suitable volume upper bound.
This intermediate review makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v22 context](../../claims/Yin_C_G1004_v22.md#origin) | I checked the motivating example and the scope of the denominator question. |
| [Finding](#finding) | [C1004 v22 statement](../../claims/Yin_C_G1004_v22.md#statement) | I checked the quantifiers and normalizations in (1) through (8), including the separate assertion for complex exponential sums. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked the powering formula, frequency bounds, uniqueness and the invariance argument. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G1004_v22.md#common) | I checked full orbits, survival of weights and the exact reduction in the sample and frequency counts. |
| [Finding](#finding) | [Repeated divisibility patterns](../../claims/Yin_C_G1004_v22.md#primes) | I checked all three masked identities, their finite lengths and the support conclusion (11). |
| [Finding](#finding) | [Multiples of both primes](../../claims/Yin_C_G1004_v22.md#descent) | I checked recovery on the shortened interval and the induction in (12), including possible cancellations. |
| [Finding](#finding) | [Squarefree classes](../../claims/Yin_C_G1004_v22.md#patterns) | I checked the finite threshold, tensor inverse, progression counts and the case of one divisor. |
| [Finding](#finding) | [Signed multiplicities](../../claims/Yin_C_G1004_v22.md#prefix) | I checked the truncation order, primitivity and survival of every nontorsion pole. |
| [Finding](#finding) | [General measure](../../claims/Yin_C_G1004_v22.md#volume) | I checked division by the full gcd, the common evaluation sum and absorption with the input measure retained. |
| [Finding](#finding) | [Last rows](../../claims/Yin_C_G1004_v22.md#tail) | I checked the reflected Gram matrix, inverse norm and rank estimate with degree loss allowed. |
| [Finding](#finding) | [Prime multiples](../../claims/Yin_C_G1004_v22.md#periods) | I checked the reduced exponents, radii, logarithmic derivative and uniform volume bound. |
| [Finding](#finding) | [Orders dividing six](../../claims/Yin_C_G1004_v22.md#six) | I expanded the two polynomials and checked all residue classes symbolically. |
| [Finding](#finding) | [Recurrence and limits](../../claims/Yin_C_G1004_v22.md#limits) | I checked the summed cost, minimality, rationality and necessary conditions for an approximation. |
| [Finding](#finding) | [C1004 v21 example](../../claims/Yin_C_G1004_v21.md#example) | I checked the factorization for two primes and the degree comparison used for context. |
| [Finding](#finding) | [C345 v140 divisor formula](../../claims/Yin_C_G0345_v140.md#divisors) | I checked inclusion and exclusion for the primitive root sum used in (9). |
| [Finding](#finding) | [C1004 v20 estimates](../../claims/Yin_C_G1004_v20.md#statement) | I checked the distinction between the initial block assumptions and the more restrictive denominator assumptions. |
| [Finding](#finding) | [C1004 v20 reflection](../../claims/Yin_C_G1004_v20.md#roots) | I checked the reflected evaluation formula (5) and smoothing inequality (6) for the coprime pair. |
| [Finding](#finding) | [C1004 v20 energy](../../claims/Yin_C_G1004_v20.md#energy) | I checked applicability of the nonzero integral resultant and energy bound (7). |
| [Finding](#finding) | [C1004 v20 radii](../../claims/Yin_C_G1004_v20.md#radii) | I checked that the radius bounds use the upper degree parameter retained in v22. |
| [Finding](#finding) | [C1004 v20 mean](../../claims/Yin_C_G1004_v20.md#mean) | I checked (10) with degree bound $2d$ and proportion $\delta/2$ for the divided pair. |
| [Finding](#finding) | [C1004 v20 comparison](../../claims/Yin_C_G1004_v20.md#barrier) | I traced the proportional agreement requirement in the displaced Jensen bound for the initial block. |
| [Finding](#finding) | [C1004 v20 envelopes](../../claims/Yin_C_G1004_v20.md#envelopes) | I checked the scale dependence of the majorant and energy used in block sampling. |
| [Finding](#finding) | [C1004 v20 sampling](../../claims/Yin_C_G1004_v20.md#sampling) | I checked the occurrence of the sum of measures in (19) and the finite initial block bound. |
| [Finding](#finding) | [C1004 v20 block](../../claims/Yin_C_G1004_v20.md#block) | I checked common factors, the constant block case and the cutoff giving (15) of v22. |
| [Finding](#finding) | [C1004 v20 evaluations](../../claims/Yin_C_G1004_v20.md#places) | I checked the complex inequalities and the index divisor in (20) for the new integral quotient. |
| [Finding](#finding) | [C1004 v20 transport](../../claims/Yin_C_G1004_v20.md#transport) | I checked the half logarithm, the sign of the kernel correction and applicability of (21). |
| [Finding](#finding) | [C1004 v20 density](../../claims/Yin_C_G1004_v20.md#density) | I checked positivity, the centered linear term and the quadratic energy cost with the same smoothing parameter. |
| [Finding](#finding) | [C1004 v20 final estimate](../../claims/Yin_C_G1004_v20.md#absorb) | I identified where the earlier argument uses the input measure bound and checked the change in v22. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithm, leading coefficient and multiplicity convention in Section 1 of arXiv 0905.0604v1. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the order factorization, integral coefficients and irreducibility statement on pages 3 and 6–7 of the 2017 notes. |
| [Finding](#finding) | [Hun74 content formula](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 on pages 162–163 for content and integral quotients over the integers. |
| [Finding](#finding) | [R3001 evidence](Yin_R_G3001_v1.md#finding) | I compared the prior digest and coverage of the v20 estimates at their original scope after forming my findings. |
| [Finding](#finding) | [S71 context](../../strategies/Yin_S_G0071.md#one-end) | I checked the stated need to control the measure of the denominator forced by agreement. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I verified the cited assignment locator only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I verified the context locator only and made no assessment of completion. |
