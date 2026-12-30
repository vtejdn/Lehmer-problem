---
author: Yin
---

# Independent review of a single integral Szegő composition in C999 v11

## Finding

**I found no mathematical gap in (1)–(4) or their supporting estimates under the stated hypotheses.**
I completed this independent review for Sheng Yin at `2026-12-30T11:22` UTC.
I checked the entire working [candidate](../../claims/Yin_C_G0999_v11.md#statement) at SHA-256 `EAC7EEBEE1CF6CB4379761B3C40BE200043F85C24640F4CD6A6DCDBF5D2E23A1`.
I was a separate Codex reviewer in a fresh context and took no part in proof development.
I formed my initial findings from this text and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the fixed input decisions, review evidence and cited source inspections with the interfaces used below.
I received no proof-development dialogue or author defense.

The conclusions give necessary conditions along any shrinking sequence with an integral output of the specified kind for each member.
The dense conclusions require $o(d)$ missing input coefficients.
This review makes no Task determination and establishes neither existence of such outputs nor a uniform gap.

### Normalization and first estimates

I used the total natural logarithm with multiplicities and the leading coefficient included.
Each summand in a root expansion of $p_j$ has modulus at most $e^\mu$, giving the stated binomial bound and finiteness at bounded degree.
Consequently $d\to\infty$.
For the power assertion in C933 v35, a drop to a proper subfield $L=\mathbb Q(\alpha^n)$ gives the unit $\gamma=N_{\mathbb Q(\alpha)/L}\alpha$ of smaller degree.
Over an embedding of $L$ the moduli of the extensions on $\alpha$ agree, so summing the positive parts of their logarithms gives $\log^+|\tau\gamma|$ for the embedding $\tau$ of $L$.
Thus $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease even if the index is one.

Even degree preserves monicity and reciprocity under either sign.
The coefficient law in C917 v193 gives $B=P\star_d K$ with both end coefficients one and with integrality preserved.
The input parameters $-\alpha_i$ have product of moduli one and include a modulus on each side of one.
Coincident kernel parameters would be real by the linear coefficient and hence give exactly the excluded pure powers.
The equality classification in C999 v6 therefore gives strict loss for every member, including repeated kernel roots.
In that argument the exceptional boundary specializations are finite because each excluded polynomial has constant term one.
The two distinct circle roots give a strictly positive quadratic loss almost everywhere, and averaging the other parameters preserves it even if the discriminant at zero vanishes.
Minimality through the same degree excludes positive output measure, and monicity excludes negative measure.
Kronecker's criterion and $B(0)=1$ give the cyclotomic product with repetitions allowed.

For each interior $j$, comparing products differing in a single slot rules out equality in the triangle bound for $|\beta_j|$.
In particular $0<T\le d$, including $T=d$ at a tie of orientations.
In C999 v4 the probability of a singleton from one pair is $2j(d-j)/(d(d-1))$.
Telescoping the conditional product costs at most $j(d-j)T/(d(d-1))$.
With $x=T/d$ and $v=j(d-j)/d$, the coefficient integral there has exponent $-v(1-(1-x)\cos t)$ and the binomial mass at the mode is $\gg v^{-1/2}$.
For $x\le1/2$ the Gaussian integral cancels the square root, and for $x>1/2$ the factor $\sqrt v e^{-vx/2}$ is bounded.
This gives (5) since $v\ge j/2$ in the first half.
These estimates use just one kernel.

An interior output forces an interior input, so reciprocity gives $q\le d/2$.
The integer $p_q-b_q$ has modulus at least one, whence $d/(q|p_q|)\le T$.
Irreducibility, constant one and positive measure give the minimal polynomial of a nontorsion algebraic integer unit.
By reciprocity the first depth from the leading term in C345 v958 is exactly $q$ with coefficient $p_q$.
Taking reciprocals in the uniform inequality (2) there gives the left bound in (1) and hence $T\to\infty$.

The reflected parameters in (6) are the negative conjugates of those in C147 v45, leaving the squared moduli of the power sums unchanged.
Separability and the nonzero integer discriminant allow (2) there at $\rho=e^{-1/d}$, with diagonal cost $O(d\lambda)$ and remaining upper cost $O(d)$.
Reflection extracts $e^\mu$ on the circle, and $|1+\rho w|^2-\rho|1+w|^2=(1-\rho)(1-\rho|w|^2)\ge0$ for $|w|\le1$.
Smoothing thus costs $1/2$ in the logarithm.
Cauchy–Schwarz costs $O(E\sqrt\lambda)=O(H)$ in the absolutely convergent expansion, also giving $\log|p_j|\ll H$ at occupied positions by coefficient extraction.
A single energy term gives $|S_h|\ll E\sqrt h\,e^{h/(2d)}$.
The reflection error is bounded by $2h\mu e^{h\mu}$ since the exterior depths sum to $\mu$.
For $\mu\le1/4$ this is $O(E\sqrt h)$ through $\lambda$, and both contributions are $O(E2^h)$ uniformly at all positive orders.

### Gaps and the last surviving coefficient

Agreement through $b$ with constant one gives agreement of the logarithmic derivatives multiplied by $X$ through $b$ as formal series.
For $n=\lfloor b/a\rfloor$ the positive orders $n,2n,\ldots,an$ suffice for Newton's identities on the powered lists regardless of their unequal lengths.
The short product has top coefficient $f_a^n$, while each long product term is bounded by $\prod_i\max(1,|w_i|)^n=e^{nm(F)}$.
This proves (7) also when $b=a$, with no use of a zeroth power sum or division by $a=0$.
In (8) the previous $i-1$ inequalities bound $|f_{j-i}|$ by $(2b/D)^{i-1}|f_{j-1}|$.
The reverse triangle inequality leaves at least $D|f_{j-1}|/2$ in $j|f_j|$, starting from the exact first coefficient.

If $T\ge\delta d$ on a subsequence, reciprocity gives $a\ge1$ and (5) gives $1\le C_1\exp(O(H)-\delta a/4)$.
Thus $a=o(d)$, and integrality at $a$ gives $|p_ak_a|^{1/a}\ge\binom da^{1/a}\ge d/a$.
The two tails in (10) follow by summing $d r^i/i$ and $O(E)(2r)^i/i$ from $i=2$ on the stated radii, where the factors have convergent logarithms eventually.

If $L=k_1\le C_2\sqrt{ad}$, the radius $\sqrt{a/d}$ costs $O_{C_2}(a)$ for the kernel, including $L=0$.
This forces $|p_a|^{1/a}\ge c_2\sqrt{d/a}$.
At $M\sqrt{a/d}$ with fixed $M>2/c_2$, dividing the input logarithmic bound by $a$ leaves the error $O(M^2E/d)=o(1)$.
Hence $D=|p_1|\gg_{C_2}\sqrt{ad}$ and $a=O_{C_2}(\lambda)$ by (6).
With $b=3a\le d/2$ the tail in (8) divided by $D$ is $O(Ea/D^2)=o(1)$ by geometric summation.
All input positions through $3a$ are occupied, so maximality of $a$ forces a kernel gap through $3a$.
Equation (7) gives $|k_a|^{1/a}\le(ed/a)^{1/3}$.
At $r=a/E$ the input cost is $O(a)$, so the resulting product bound divided by $d/a$ is $O(d^{-1/6}\sqrt\lambda\,a^{-1/3})=o(1)$.

Otherwise one can pass to $L/\sqrt{ad}\to\infty$.
Then $b=\lfloor L^2/(16d)\rfloor\le d/16$ has $b/a\to\infty$, and $2b/L\le L/(8d)\le1/8$ bounds the kernel tail in (8) by $L/7$.
This forces the input gap through $b$.
At $r=a/L$ the quadratic cost is $O(da^2/L^2)=o(a)$, giving $|k_a|^{1/a}\ll L/a$.
For $x=d/a$ and $y=d/L$ the two floors leave $n\sim x/(16y^2)\to\infty$.
The inequalities $y\ll |p_a|^{1/a}\le e^{\mu/a}(ex)^{1/n}$ first give $\log y=o(\log x)$, then $n=x^{1-o(1)}$, so the upper bound tends to one.
For $a\to\infty$ the lower limit is at least $e^{\delta/4}$ by (5), and for bounded $a$ the integer $|p_a|\ge2$ gives uniform separation.
These subsequence alternatives prove $T=o(d)$ and exclude either tied orientation eventually.

### Signs, support and the multiplier polynomial

Conjugate pairing leaves even multiplicities at both real parameters by the product one and even degree.
Each pair contributes $t_i=2(1-\Re\xi_i)$ to $T$.
Conditional on the pair counts, independent singleton choices give means $1-t_i/2$, and a double choice gives one.
Marking whole pairs with probabilities $t_i/4$ realizes exactly these means even at the endpoints.
The marked slots in a uniform ordering give the stated sampling without replacement.
Multiplication by the remaining sign sum cancels each of the $s$ sampled factors in turn, giving (11) with the separate initial ratio $1-2p$.

When $p\le1/2-\epsilon$, the initial ratio is at least $2\epsilon$.
Given a ratio at least $\epsilon$ and $s/d\le\epsilon^2$, the next ratio is at least $(2\epsilon-s/(d\epsilon))/(1-s/d)\ge\epsilon$.
For $p\le1/16$ the initial ratio is at least $1-4p$.
With that lower bound at step $s$ and $s/d\le1/8$, the loss from one at the next step is at most $(2+2/3)p/(7/8)\le4p$, including $p=0$.
The exponential moment of the independent marks is bounded by $\exp((e-1)T/4)$.
For fixed $\eta$ the tail costs at most $2e^{-\eta d/4}$ in comparing the mean with $\mathbb E u^{2M}\ge u^{T/2}$, including $M=0$.
This cost is negligible against $\epsilon^{T/2}$ for fixed $\epsilon$ and against $e^{-4pT}\ge e^{-T/4}$ uniformly in the second range.
This proves positivity and (12), using $\log(1-4p)\ge-8p$ there.
At occupied positions in (2), integrality gives $|p_j|\ge C_1^{-1}e^{\epsilon T/4}$ with an absolute prefactor.
Reciprocity reflects the estimates with the chosen sign fixed.

Choose $2\epsilon_0$ strictly below the threshold of C345 v332 for fast degree two, with $\epsilon_0<1/4$.
An empty band and its reflection leave three disjoint intervals eventually, since $w=\lceil\epsilon_0d\rceil$ satisfies $w/(d/2)\to2\epsilon_0$.
Both extreme rows survive, and their common divisor with the middle row divides $P$ with width at most $2w<d$.
Localization at $X$ preserves irreducibility here since $P(0)=1$, so the gcd including content is a Laurent unit.
The full phase-zero diagonal would have zero measure or measure bounded below absolutely by (2) there.
This rules out infinitely many empty bands, and (2) here with (6) gives $T\ll H$.

The normalized coefficient of $X^h(1+X)^{d-2h}$ at $j$ is $(j)_h(d-j)_h/(d)_{2h}$, vanishing past either end and equal to one for $h=0$.
This verifies $W(j)=\beta_j$ on the full grid.
The largest $2h$ factors of $d!$ have geometric mean at least $d/e$, and $e_h(t)\le T^h/h!$.
On $|z|\le R\le d$ the numerator factors cost at most $(R+h)^h(2d)^h$.
Splitting the first power as in (13) gives the exponential series plus the uniform error $\sum_{h\ge1}(4e^3T/d)^h=o(1)$.
On $|z|\le5d$ the two bounds $(7d)^h$ give $\exp(49e^2T)$, so a single absolute $C_3$ suffices.

### Minors and interpolation

The shifted binomials take integer values also for negative arguments, by the identity following (14).
A nonzero minor therefore has modulus at least one.
After extracting the occupied $p_j$, the column norms on the radius $R$ disk are bounded by $M_R(R/r)^h e^{O(r)}$ since $R\ge r$ and $h\log(2er/h)=O(r)$ for $1\le h<r$.
The bound includes $h=0$.
In the scaled variable, Cauchy's bound applies to each coefficient without a further radius factor.
Only distinct powers contribute to the determinant.
Sorting their orders and subtracting $0,\ldots,n-1$ gives the factor $(L/R)^{n(n-1)/2}$ and a residual sum at most $n!(1-L/R)^{-n}$.
The permutation expansion costs another $n!$, absorbed together with $2^n$ in $e^{O(nr)}$.
For $n=2m$ and $2m+1$ the largest possible sums are respectively $nr-m(m+1)$ and $nr-(m+1)^2$, both at most $n(r-n/4)$.
In particular $S=r(r-1)$ for a full minor.

For (16) the ordered distances from node $i$ contribute at least $(\eta R/r)^{r-1}i!(r-1-i)!$ to the denominator, and each numerator factor costs at most $2R$.
Summing gives the claimed bound for $r\ge2$, with constants sufficient at $r=1$.
Greedy selection removes at most $r+\alpha R/4<\alpha R$ points over $r$ steps eventually when $R/r\to\infty$.
The constants can therefore depend just on the fixed proportions.

### The first occupied index

Assume (17) on a subsequence, with $c_*\le1/100$.
The series $XP'(X)/P(X)$ vanishes through order $q-1$ and gives $|s_q|=q|p_q|$ at order $q$.
Here $q=o(\lambda)$, so (6) applies at $q$ and yields (18) together with $d/T\le |s_q|$ and $T\ll H$.
The floor defining $r$ retains at least $\tfrac12 d^{1/2-6c_*}$ eventually.
For fixed $B_0,A$ we have $R/r\gg B_0\sqrt d/\lambda$, $L/R=AqT/(B_0d)=o(1)$ and $R/d\ll B_0\sqrt{q\lambda}\lambda^{-6q}=o(1)$ uniformly, including $q=1$.

With $\gamma=\lambda^{-4}$ the relative contribution after $q$ through $\lambda$ is $O(\sqrt q\,\lambda^{3/2}\gamma)=o(1)$.
The logarithm of the remaining geometric upper bound is at most $O(\lambda)-4(\lfloor\lambda\rfloor+1-q)\log\lambda$, which tends to minus infinity.
At a running maximum $v_k\ge1$ this controls every error term in Newton's identity at $k+q$ since its earlier indices are below $k$.
The leading term gives the multiplier at least a constant times $\lambda^{2q-1}/(Aq)$, diverging uniformly since this expression increases from $\lambda/A$ for large $\lambda$.
A maximum through $uq$ must therefore be exceeded at some $k+q$ in $(uq,(u+1)q]$ for every $0\le u<Ar$.
This gives $Ar$ distinct occupied positions.
At radius $\lambda^{-8}$ the absolute logarithmic series divided by $r$ costs $O(\sqrt\lambda(2/\lambda^2)^q)$ uniformly, giving (19).

For $n=2r$ the row cost is at most $16Aqr^2\log\lambda+O(r^2)$ and $TR/d=B_0r$ bounds the multiplier cost by $O_{B_0}(r^2)$.
The exact coefficient of $\log(R/r)$ after using $L/r=Aq$ is $r(r-1)-r(2r-1)=-r^2$.
The remaining spacing cost is $r(2r-1)\log(Aq)$.
Thus (20) divided by $r^2\lambda$ is at most $16Ac_*-1/2+o(1)$ since $\log(2q)=o(\lambda)$.
Full rank is impossible once $16Ac_*<1/4$.

The binomial basis gives a nonzero pair from a column relation, and normalization is legitimate even if one polynomial is zero.
The quotient by $Ar$ linear factors is entire, also when $G$ vanishes identically.
On the outer circle each factor has modulus at least $R-L$, and on the inner disk it has modulus at most $R/2+L$.
Their ratio is eventually at most $3/5$.
For the resulting small bound on $G$, the two interpolation intervals have fixed positive proportions of $R$ and use all integer nodes, including unoccupied ones.
Equations (5) and (12) respectively cost $C_1e^{-B_0r/16}$ for $W$ and $2e^{B_0r/256}$ for its inverse on the indicated intervals.
Hence $C_4,C_5$ are independent of all three choices.
First take the integer $B_0$ with $15B_0/256>\log(C_4C_5)+2$.
Then take an integer $A\ge2$ with $A\log(5/3)>(C_3+1)B_0+2$, which absorbs the prefactor in the bound for $G$.
Finally fix $0<c_*<\min(1/100,1/(64A))$.
The exponents in both norm estimates are now strictly negative multiples of $r$, including the term from $e^{-B_0r}$.
This contradicts normalization and excludes every subsequence satisfying (17) for this absolute choice.

### Dense support and primes

Missing $o(d)$ positions ensures a full block with at least $L/2$ occupied positions and leaves positive proportions in each of the two fixed interpolation intervals.
The estimate is uniform over the possible starting points $s$ since the disk $|z-s|\le4d$ lies in $|z|\le5d$.
Thus the first two costs per row in (15) are $O(H)$ independently of $C_6$.
With $n=\lceil9r/5\rceil$ the coefficient of $r\lambda$ is bounded above by $11/40-81/200=-13/100$, with rounding cost $O(r+\lambda)$.
The stated choice of $C_6$ makes the upper bound negative eventually and gives $k<n$, hence $k\le9r/5$.

The coefficient and binomial bounds give the stated entry bound $Y$.
Each independent row has at most $4rYQ+1$ integer images on the box.
Since $11k\le99r/5<20r$, their joint count is at most $(6rY)^{11k}<Q^{2r}$, also for rank zero.
The difference of two preimages annihilates every row by rational linear dependence and has coordinates bounded by $Q$.
On the larger disk the shifted binomials cost at most $(5d)^r$, so $\log Q=O(r\lambda)$ and (13) give the asserted bound for $G_1$.
The factor ratio $(d+L)/(4d-L)$ tends to $1/4$, and $r\lambda=o(L)$ because $11/20>1/2$.
The block zeros therefore give exponential decay on $|z-s|\le d$, which contains the full grid.
Since $H=o(L)$, every integer $p_jG_1(j)$ has modulus less than one there, even to the left of the block.
Missing positions have both entries zero.

Clearing by $(r-1)!$ and bounding each linear factor's coefficient sum by $1+2d$ costs $\exp(O(r\lambda))$ in total, and division by the joint gcd preserves (3) and the upper bound.
Independence of the basis gives a nonzero pair.
There are more than $r$ occupied positions in $[d/4,d/3]$ with positive multipliers, excluding either polynomial being identically zero.
After temporary normalization the two occupied sets give (16) with absolute costs.
The second interpolation loses $T/256$ against the first gain $T/16$, leaving $15T/256$.
The larger norm being one gives $T\le(256/15)r\log C_{10}$.

Returning to the primitive pair, at least one reduction is a nonzero polynomial for every prime.
For $\ell>r$ the common zero set has at most $r-1$ classes.
Every other class gives the same nonzero linear functional at $j$ and $j+\ell$, so the two rows in its kernel have determinant zero modulo $\ell$, including zero rows.
The same pair works simultaneously for all primes, with the exceptional set allowed to vary.
The ceiling in $r$ is covered by $C\ge C_6+1$ and $\ell>d$ gives an empty range.
The final exclusion test counts distinct classes with cross-product nonzero modulo the prime.

### Source evidence and scope

I found the cited evidence adequate for these uses.
I used Den09, arXiv v1, §1, for the total measure and Smy08, arXiv v2, printed p. 322, for Kronecker's criterion in the product form recorded in the source inspection.
The questioned height normalization and separate resultant argument play no role.
I relied on the local inspections for these statements and did not re-audit the original source proofs.

I checked the fixed project inputs at their indicated uses, including the scope of the existing reviews of strict loss, the first coefficient and the phase-zero gap.
The body before the assessment of C999 v6 reproduces the R2856 digest with one terminal line feed.
The corresponding C345 v958 body reproduces the R2165 digest on excluding the later sentence carrying the minimal polynomial assumption into the applications after (2).
That assumption is explicit in (2) and holds here.
I used the reviewed input theorems at those scopes without recursively rechecking all their antecedents.
The two-output comparisons in the introduction supply context only.

The output with no interior coefficient is exactly $1+X^d$ in this normalization, realized by the kernel of that name with $a=0$.
The pure powers give $P(X)$ and $P(-X)$ before orientation, and both give $T=0$ and $p_q-b_q=0$ after orientation.
The necessary estimates leave open whether the indicated integral output exists for growing $q$ or whether all proposed dense outputs fail the congruence test.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v11 question](../../claims/Yin_C_G0999_v11.md#origin) | I checked the scope of the comparison with the earlier results. |
| [Finding](#finding) | [C999 v11 statement](../../claims/Yin_C_G0999_v11.md#statement) | I checked the hypotheses, orientation, quantifiers and all assertions (1)–(4). |
| [Finding](#finding) | [C999 v11 basic bounds](../../claims/Yin_C_G0999_v11.md#bounds) | I checked strictness, integer spacing, reflection, smoothing and (5)–(6). |
| [Finding](#finding) | [C999 v11 coefficient gaps](../../claims/Yin_C_G0999_v11.md#gaps) | I checked the powered lists and both Newton arguments in (7)–(8). |
| [Finding](#finding) | [C999 v11 last coefficient](../../claims/Yin_C_G0999_v11.md#spread) | I checked (9)–(10), both subsequence cases and the contradiction in each. |
| [Finding](#finding) | [C999 v11 positivity](../../claims/Yin_C_G0999_v11.md#signs) | I checked the pairing law, recurrence, tails, uniformity of (12) and (2). |
| [Finding](#finding) | [C999 v11 occupied band](../../claims/Yin_C_G0999_v11.md#bands) | I checked the relative width, row gcd and upper bound for the parameter. |
| [Finding](#finding) | [C999 v11 multiplier polynomial](../../claims/Yin_C_G0999_v11.md#analytic) | I checked the full grid identity and both disks in (13). |
| [Finding](#finding) | [C999 v11 minors](../../claims/Yin_C_G0999_v11.md#det) | I checked integer entries, the sum over distinct powers and (14)–(16). |
| [Finding](#finding) | [C999 v11 initial positions](../../claims/Yin_C_G0999_v11.md#early) | I checked the scales in (17)–(19), weighted tail and growing maxima. |
| [Finding](#finding) | [C999 v11 initial determinant](../../claims/Yin_C_G0999_v11.md#small) | I checked (20), normalized polynomials, disk decay and the order of choices. |
| [Finding](#finding) | [C999 v11 dense support](../../claims/Yin_C_G0999_v11.md#dense) | I checked rank, the small integer relation, extension to the grid and coefficient size. |
| [Finding](#finding) | [C999 v11 prime reductions](../../claims/Yin_C_G0999_v11.md#primes) | I checked both norm bounds, joint primitivity and exceptional classes. |
| [Finding](#finding) | [C999 v11 limits](../../claims/Yin_C_G0999_v11.md#limits) | I checked the excluded outputs and the conditional scope of the test. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable formula in arXiv v1, §1, including the leading term. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used the product and multiplicity convention for Kronecker on printed p. 322 of arXiv v2. |
| [Finding](#finding) | [C933 v35 degree records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), same-degree competition and the norm descent for powers. |
| [Finding](#finding) | [C917 v193 composition](../../claims/Yin_C_G0917_v193.md#operators) | I used (2) at the even input degree with the real reciprocal kernel convention. |
| [Finding](#finding) | [C999 v6 strict loss](../../claims/Yin_C_G0999_v6.md#statement) | I applied (1) and excluded each equality case for the unpadded input. |
| [Finding](#finding) | [C999 v6 specialization](../../claims/Yin_C_G0999_v6.md#polarization) | I checked the distinct-root condition for the boundary specialization used in strictness. |
| [Finding](#finding) | [C999 v6 mixed moduli](../../claims/Yin_C_G0999_v6.md#quadratic) | I checked the positive loss for the chosen pair even when the bound at zero vanishes. |
| [Finding](#finding) | [C999 v6 equality cases](../../claims/Yin_C_G0999_v6.md#averaging) | I checked the averaging scope, repeated parameters and record consequence. |
| [Finding](#finding) | [C999 v4 single kernel](../../claims/Yin_C_G0999_v4.md#first) | I checked both estimates in (4) at the chosen orientation. |
| [Finding](#finding) | [C345 v958 first coefficient](../../claims/Yin_C_G0345_v958.md#statement) | I checked the unit hypothesis and the uniform dependence on the total measure in (2). |
| [Finding](#finding) | [C345 v958 first depth](../../claims/Yin_C_G0345_v958.md#first) | I checked the indexing and the vanishing lower moments used to obtain (2). |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | I checked (2) at the stated smoothing radius for the original discriminant. |
| [Finding](#finding) | [C999 v1 Newton induction](../../claims/Yin_C_G0999_v1.md#occupancy) | I compared the earlier induction with the absolute value version proved in (8). |
| [Finding](#finding) | [C999 v7 sampling](../../claims/Yin_C_G0999_v7.md#kernel) | I checked the pair marks and uniform ordering before any replacement of sampled positions. |
| [Finding](#finding) | [C345 v332 band gap](../../claims/Yin_C_G0345_v332.md#statement) | I used (2) for three integral Laurent rows at fast degree two and phase zero. |
| [Finding](#finding) | [C345 v332 row content](../../claims/Yin_C_G0345_v332.md#comparison) | I checked the phase restriction and restoration of the common factor. |
| [Finding](#finding) | [C999 v4 expansion](../../claims/Yin_C_G0999_v4.md#small) | I checked the coefficient extraction in (7) used to define the multiplier polynomial. |
| [Finding](#finding) | [C999 v5 grid values](../../claims/Yin_C_G0999_v5.md#nodes) | I checked the falling factorial identity in (5) and its extension by symmetry. |
| [Finding](#finding) | [C999 v7 affine comparison](../../claims/Yin_C_G0999_v7.md#statement) | I checked the introductory description of the two-output hypothesis across embeddings. |
| [Finding](#finding) | [C999 v8 radius comparison](../../claims/Yin_C_G0999_v8.md#statement) | I checked the introductory distinction between the radius bound and the affine hypothesis. |
| [Finding](#finding) | [R2856](Yin_R_G2856_v1.md#finding) | I checked prior coverage of the strict inequality and the unpadded application. |
| [Finding](#finding) | [R2165](Yin_R_G2165_v1.md#finding) | I checked prior coverage of (2) for moving powers of nontorsion units. |
| [Finding](#finding) | [R562 v332](Yin_R_G0562_v332.md#primitive-relative-band-gap-review) | I checked prior coverage of the uniform gap above the common factor at phase zero. |
