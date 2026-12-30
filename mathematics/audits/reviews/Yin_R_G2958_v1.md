---
author: Yin
---

# Simultaneous trace moduli and the discriminant of a strict record

## Finding

At 2026-12-30T21:00 UTC I found no mathematical gap in the entire [working candidate C992 v29](../../claims/Yin_C_G0992_v29.md#statement), including (1)–(7) and the stated consequences.
The SHA-256 of the complete file I reviewed was `B4F2243503F07DA886E529AAA73BEB9CA5405D3FB90EE60B5309678ABAA05445`.
The bound is uniform over the indicated fields, moduli, periods and representatives on the tail of any shrinking sequence of strict records.
It counts $v_p(A)$ levels when $p\nmid T$ and exactly one level at each $p\mid\gcd(A,T)$.

Sheng Yin is the human record author.
I was the delegated AI reviewer in a separate context and took no part in developing the proof.
The assignment identified the revision, questions to test and adoption notices for earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical arguments of its cited inputs before consulting their decision tables, earlier findings or source audits.
I then checked the selected decisions, the scope of the relevant reviews and the source evidence listed below.
I received no proof development dialogue or author defense.

### Records and the two quotients

Bounded degree and bounded measure bound the integer coefficients, so $d\to\infty$.
On the tail, a zero root or a proper factorization would yield a smaller degree with positive measure at most $\mu$.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, and Smyth's strict threshold gives reciprocity and constant coefficient one.
Irreducibility and $\mu>0$ exclude torsion roots.
For $L=\mathbb Q(\alpha^n)\subseteq F=\mathbb Q(\alpha)$, all extensions of a given embedding of $L$ have the same modulus on $\alpha$.
Thus $\gamma=\mathrm N_{F/L}\alpha$ has total measure $\mu/[L:\mathbb Q(\gamma)]>0$.
A proper inclusion would contradict strict minimality, so every power preserves degree and separates the conjugates.

Reciprocity gives $t_{-j}=t_j$ and logarithmic differentiation gives $R/P=\sum_{j\ge0}t_jX^j$ with integer coefficients.
Multiplication of the series congruence by $PG$ gives integral $Y$, and $aY(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$.
The candidate uses $f=Y/P$, so the function called $f$ in v25 is $f/G$ here.
Adjoining the roots to $K$ for that calculation repeats each embedding equally often and preserves the congruence and the mean.
The finite coefficient maxima of $(Y,P)$ and $(Y,PG)$ are one, and integrating the logarithm of the archimedean maximum for $(Y,P)$ gives $H$.
The boundary logarithms are integrable even at zeros on the circle.
Since $m(G)=0$ and $|G|\le2$, each of $\log^+|G|$ and $\log^+|1/G|$ has integral at most $\log 2$.
This proves the two directions of the comparison even for a zero trace class.

### Precision at the finite places

A nonzero rational integer $s$ belongs to $(a)$ exactly when $v_p(s)$ dominates every $\operatorname{ord}_{\mathfrak p}(a)/\operatorname{ord}_{\mathfrak p}(p)$ over each $p$.
The conditions separate over rational primes, giving $h_p=\lceil b\rceil$ for the maximum $b=v(a)$ over $p$.
This calculation extends the contraction argument in v28 to arbitrary support of $(a)$.
Periodicity of the representatives therefore gives periodicity of the integer traces modulo $A$.
Using the first $T$ actual traces gives $PE^0\equiv GR\bmod A$.
For $M=M_p$ the integral cyclotomic basis and separability of $X^M-1$ modulo $p$ give unramified reduction and distinct grid points.
Evaluations of integer polynomials on that grid retain integer or infinite valuation in the common extension with $v(p)=1$.

For $p\nmid T$ write $h=h_p$ and $s_\xi=v(E^0(\xi))$.
At a grid point $v(P(\xi))+s_\xi\ge h$, so $s_\xi\le h-j$ implies the required precision $j$.
The moment matrix is a Vandermonde matrix times its transpose and has determinant $\operatorname{disc}P$, including when $d>T$.
Fourier inversion of the periodic traces gives the displayed sum in the candidate with entrywise error in $p^h$.
Each error column costs at least $h$ in valuation, and each frequency can replace at most one such column in a nonzero determinant term.
Its saving is at most $(h-s_\xi)_+$ since $T$ is a unit.
Integrality of each finite $s_\xi$ gives the identity $\sum_{j=1}^h r_{p,j}=\sum_\xi(h-s_\xi)_+$, with zero summand for $s_\xi=+\infty$.
This gives $v_p(\operatorname{disc}P)\ge dh-\sum_j r_{p,j}$.
In particular a trace list zero modulo $p^h$ gives the full lower bound $dh$ on the discriminant valuation.
Here $B_p(\xi)=E(\xi)$ differs from $E^0(\xi)$ by an element of valuation at least $b$.
As $h-1<b\le h$, the cut $\min(b,h-j+1)$ is strictly above $h-j$ and at most $h-j+1$.
It detects exactly the same points even with fractional $b$ or cancellation at the threshold.

For $p\mid T$, the Vandermonde equations on distinct visible roots force $z^T=1$ individually, hence $z^M=1$ since their orders are prime to $p$.
Reciprocity and unramified evaluation give $v(P(\xi))\ge1$ at every selected inverse lift.
The moment matrix over $\mathbb F_p$ has rank at most $r_{p,1}$, as is seen after scalar extension.
Lifting a completed kernel basis over $\mathbb F_p$ to columns over $\mathbb Z_{(p)}$ gives a unit determinant change and at least $d-r_{p,1}$ columns divisible by $p$.
This includes the empty visible set and proves (3) at the single retained level.

On the grid each rotated quotient satisfies $af(\omega\xi)=E(\omega\xi)$.
Summation in characteristic zero cancels the factor $k_p$ exactly and retains the coefficients at indices $k_p l$.
Replacing those coefficients by the traces costs an error of valuation at least $b$.
In the reduction of the trace sum the geometric sum for a visible $z$ is $M$ if $(z\bar\xi)^{k_p}=1$ and zero otherwise.
The power $k_p$ permutes the $M$-th roots, so the reduction is $M m_{\bar\xi^{-1}}$.
When $p\mid m_{\bar\xi^{-1}}$, the trace sum has valuation at least one by unramifiedness, and otherwise it is a unit.
This proves the strict cut $\min(b,1)$ for arbitrary multiplicities, including $p=2$ and $M=1$.

### One set of exponents and the cosets

The one-variable argument of C904 v309 applies directly to the nonzero pair $(Y,P)$.
The common analytic denominator gives averaged squared coefficient mass at most two, and the shift bound applies to every retained index set of size at most $2s_0$ for the same $s_0$ shifts.
At full rank the first independent rows give mean log absolute determinant after division at least $-2s_0H$ by triangularity and integrality of the original determinant.
At least $s_0$ indices lie outside the shifts.
Using $s_0$ of them in the squared norm estimate with $\tau=c e^{-4H}$ gives an upper bound $-2s_0H+(s_0/2)\log(2C_0c)$, strictly smaller for one absolute choice of $c$.
Each separate set of translates is independent, so the relation has both entries nonzero.
Removing their common translation gives (5) with no field degree factor.
Rotations change coefficients only, and the product denominator and each numerator summand add $k_p$ exponents from this same set.
The resulting width parameter is $k_p L$ even if the numerator cancels.

For a large layer $M_p\ge R_0$, and the product of $k_p$ over the distinct relevant primes divides $T$.
At most one exceeds $\sqrt T$, and its own $M_p$ suffices for that group.
Each time a new group starts among the remaining primes, its first factor times the previous group's product exceeds $\sqrt T$.
Pairing the first two groups and the next two would therefore give a product greater than $T$ if there were four such groups.
Factors equal to one cause no new group.
Dividing $T$ by each group's product gives the asserted common divisor for the remaining groups.

For $B^n\le R_0^{1/4}$, two of the $B^n+1$ fractional part vectors for the same $w/T'$ in a group lie in one cube of side $1/B$.
Their difference gives $1\le q\le B^n$ with $|qw_i-l_iT'|<T'/B$ for every generator.
Division by $c=\gcd(q,T')$ gives a permutation exponent $u$ modulo $N$, with $N\ge\sqrt{R_0}/B^n\ge R_0^{1/4}$ and $N\mid M_p$ for every prime there.
The signed representatives after substitution span at most $2nk_pLN/B=\eta_pN\le R_0N/(16M_p)$.
As this span is less than $N$, collecting equal exponents leaves distinct residues.

The product denominator representing $B_p$ has finite orders on the coset and $B_p$ is regular there.
At the minimum order $l$ all lower Euler derivatives of the denominator vanish everywhere on that coset.
Euler differentiation preserves the support inclusion.
The product rule therefore identifies the numerator derivative list with $B_p$ times the denominator derivative list pointwise, including at higher order zeros.
This calculation precedes reduction and allows $l\ge p$.
For each nonzero list separately, division by one of its values of minimum valuation gives integral values with a unit among them, even for fractional or negative minima.
Fourier inversion with $N$ a local unit gives integral collected coefficients.
The unit value ensures a nonzero reduction, so the degree bound after shifting excludes at most $\eta_pN$ points from attainment of that list's minimum.
Outside the union of the two exceptional sets the quotient valuation is the difference of the original minima simultaneously for every threshold.
If the numerator list vanishes everywhere, the quotient is zero wherever the denominator list is nonzero.
Thus the sparse cosets in any layer contain at most $2\eta_pM_p\le R_0/8$ selected points in total.
In a large layer at least $7r_{p,j}/8$ points then have at least $7N/8-1$ partners each, which proves (7) with an absolute constant as $N\to\infty$.

### Charging all levels to one index per group

Degree preservation gives a finite integral order index and the square of the basis change determinant gives the discriminant ratio.
The Vandermonde row norms for $P_N$ are bounded by $\sqrt d\max(1,|\alpha|^N)^{d-1}$, giving $2\log I_N\le d\Delta+2N(d-1)\mu$.
For each ordered pair of distinct roots $x,y$ the product over nonidentity rotations contributes $(x^N-y^N)/(x-y)$ up to sign.
Both orders together give the squared factor in the ratio.
The diagonal contributes $\pm N^d(\prod_x x)^{N-1}$, a unit at every prime in this group because $p\nmid N$ and the roots are units.
This qualification is local.
The resultants for nonidentity rotations are nonzero since equal $N$-th powers of distinct conjugates are impossible.

Fix a prime in the group and one nonidentity rotation.
For each point with $l_\xi>0$, the largest counted index is at least $l_\xi$, so both polynomial evaluations lie in $p^{l_\xi}\mathcal O$ by (3).
Distinct points have unit differences and Lagrange interpolation over $\mathcal O$ surjects onto all the prescribed residue classes at once.
Multiplication by $P(\omega X)$ modulo the monic $P$ has the displayed quotient as cokernel and the resultant as determinant.
Writing $e=\operatorname{ord}_{\mathfrak P}(p)$, diagonalization gives source length $e\,v(\operatorname{Res})$ and target length $e\sum_\xi l_\xi$.
The surjection thus gives $v(\operatorname{Res})\ge\sum_\xi l_\xi$ even with ramification.
Every ordered pair of distinct points in a coset determines one initial point and a unique nonidentity rotation.
Its repeated occurrences across levels are included in that single length estimate.

Consequently $v_p(I_N^2)$ dominates the sum of the ordered pair counts over all large layers at $p$.
The same rational integer works at every prime of this group, so weighting by $\log p$ and summing uses at most $2\log I_N$ once per group.
Using (7), dividing by $Nd$ and summing over at most four groups gives $W\ll\mu+\Delta/R_0^{1/4}$.

### Constants, sources and limits

In summing (3) the primes dividing $A$ use at most $dD$ of the logarithmic discriminant, and all small layers together cost at most $R_0\log A_*$.
This proves (6) even when no layer is large, including $A=1$, with $W=0$ in that case.
If there is a large layer, $T/R_0\ge1$ absorbs the ceiling in $B$ up to an absolute factor.
When $B^n>R_0^{1/4}$, taking logarithms gives $\log R_0<4n\log B$.
I used $\log R_0\sim\log d$, $n\log(2nL)\ll e^{8H}$ and $\log(T/R_0)\le\log^+(T/d)+6\log\log(2d)$.
The mixed term with $\log\log(2d)$ is bounded by an absolute multiple of $e^{8H}+(\log\log(2d))^2$, and the last square is $o(\log d)$.
This proves the second alternative uniformly.

C933 v233 gives $\log d-D\to\infty$ for the irreducible units here, and integrality gives $D\ge0$.
Voutier's Corollary 2 applies to a nonzero nontorsion root of degree $d\ge2$ with $d\,h(\alpha)=\mu>2/\log^3(3d)$.
Thus $\Delta/R_0^{1/4}\ll d^{-1/4}\log^{5/2}(2d)=o(\mu)$ and $DR_0/d\ll\log^{-5}(2d)=o(\mu)$.
Dividing (6) by $1-R_0/d$ in the remaining cases proves the first alternative with an absolute constant.
For $A_*\ge d$ the diverging deficit excludes this alternative.
For $T\le d^{1+o(1)}$, the relation $\log^+(T/d)=o(\log d)$ excludes bounded subsequences of $H$.
Under the period bound in (2) one has $e^{8H}\gg\log d$ or $e^{4H}\gg(\log d)^\epsilon$.
Taking logarithms gives the stated minimum of the two coefficients.

I found the recorded source evidence sufficient at the indicated interfaces.
I used the existing inspections, including the statement-level bound in Vou96, without reauditing the original publications or the full proofs of the earlier Claims.
The earlier single-prime and optimal sampling bounds serve as comparisons.
This intermediate finding supplies no higher precision at primes dividing $T$, no construction of a suitable modulus or lift of bounded cost, and no verdict on the common Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v29 context](../../claims/Yin_C_G0992_v29.md#origin) | I checked the comparisons with the single-prime result and the restricted sampling problem. |
| [Finding](#finding) | [C992 v29 statement](../../claims/Yin_C_G0992_v29.md#statement) | I checked the record assumptions, total measure, arbitrary representatives, surviving modulus, alternatives (1) and consequences (2). |
| [Finding](#finding) | [Trace determinant](../../claims/Yin_C_G0992_v29.md#layers) | I checked both cases of (3), the contraction, invisible roots and every retained level. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0992_v29.md#detection) | I checked the whole fiber, strict thresholds in (4), fractional valuations and common support in (5). |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G0992_v29.md#groups) | I checked (6), the four-group bound, the large parameter case and one simultaneous approximation per group. |
| [Finding](#finding) | [Cosets](../../claims/Yin_C_G0992_v29.md#cosets) | I checked separate normalizations, vanishing lists, the common exceptional set and the ordered count (7). |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0992_v29.md#index) | I checked the diagonal factor, local lengths, all rotations and the sum over levels and rational primes for fixed $N$. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0992_v29.md#conclusion) | I checked the absolute error terms, the two growth statements and the limits at shared primes. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted domain and total measure with the conditional scope of this intermediate result. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease, bounded-degree finiteness, unit condition, reciprocity and all-power norm descent. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I applied (1) with the original degree and total measure to obtain divergence of the deficit. |
| [Finding](#finding) | [C933 v233 weights](../../claims/Yin_C_G0933_v233.md#weights) | I checked the uniform range of (8) with all relative degrees equal to one. |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the specialization at $x=1/\mu$ in the bounded relative degree case. |
| [Finding](#finding) | [C992 v25 notation](../../claims/Yin_C_G0992_v25.md#statement) | I matched the coefficient field, both quotients and the embedding average in (1)–(2). |
| [Finding](#finding) | [C992 v25 traces](../../claims/Yin_C_G0992_v25.md#trace) | I checked the series identity, integrality, nonvanishing and both integral heights with the full period denominator. |
| [Finding](#finding) | [C992 v10 hypotheses](../../claims/Yin_C_G0992_v10.md#statement) | I checked visibility, repeated roots and the empty least common multiple. |
| [Finding](#finding) | [C992 v10 period](../../claims/Yin_C_G0992_v10.md#period) | I used the Vandermonde equations with period $T$ and the unramified grid with order $M_p$. |
| [Finding](#finding) | [C992 v28 comparison](../../claims/Yin_C_G0992_v28.md#statement) | I checked which restrictions on multiplicity and sampling apply to the earlier optimal test. |
| [Finding](#finding) | [C992 v28 precision](../../claims/Yin_C_G0992_v28.md#precision) | I checked the ceiling of the maximal normalized valuation separately for each rational prime. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I checked the finite coefficient maxima and averaging over all embeddings. |
| [Finding](#finding) | [C904 v309 common exponents](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable relation for the pair $(Y,P)$ and the two absolute size estimates. |
| [Finding](#finding) | [C904 v284 initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked preselection of the rows, triangular scaling and the determinant bound (5). |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I matched the mass, shift parameter, simultaneous index sets and absolute constants in (1)–(2). |
| [Finding](#finding) | [C992 v27 range](../../claims/Yin_C_G0992_v27.md#statement) | I checked the prime and period restrictions on the comparison in the opening section. |
| [Finding](#finding) | [C992 v27 exponents](../../claims/Yin_C_G0992_v27.md#box) | I checked the common translation and both height exponents in (11). |
| [Finding](#finding) | [C992 v27 values](../../claims/Yin_C_G0992_v27.md#values) | I checked the Euler derivative and inversion steps and the change to two separate minima in v29. |
| [Finding](#finding) | [C992 v27 period](../../claims/Yin_C_G0992_v27.md#period) | I compared the earlier least-period counting argument with the new grouping of primes. |
| [Finding](#finding) | [C904 v10 approximation](../../claims/Yin_C_G0904_v10.md#cosets) | I checked the cube difference, division by the gcd and the signed representatives on each generator. |
| [Finding](#finding) | [C904 v55 hypotheses](../../claims/Yin_C_G0904_v55.md#statement) | I checked the torsion quotient exclusion and the normalization of the discriminant loss. |
| [Finding](#finding) | [C904 v55 index](../../claims/Yin_C_G0904_v55.md#index) | I checked the discriminant ratio and (4) at the common positive power $N$. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used the arXiv v1 convention in Section 1, pages 1–2, with leading coefficient and multiplicities. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I used the author manuscript, Section 1, pages 1 and 3–4, Corollary 2 at statement scope for total logarithmic measure. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on printed page 169 for the eventual irreducible minimizers. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR electronic edition, Part I, Section 1.2, pages 1–4, for integrability at boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the cyclotomic integer ring statement in the author notes, pages 6–7, at orders prime to the residue characteristic. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked conversion from integer ideal exponents to valuations with $v(p)=1$ against Section 2, page 4. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I verified the earlier review of the record reduction and the norm argument in C933 v35. |
| [Finding](#finding) | [R2817 v1](Yin_R_G2817_v1.md#finding) | I checked coverage of the uniform deficit and its degree-preserving case in C933 v233. |
| [Finding](#finding) | [R2950 v1](Yin_R_G2950_v1.md#finding) | I checked coverage of the unrestricted trace identity and the two heights in C992 v25. |
| [Finding](#finding) | [R2871 v1](Yin_R_G2871_v1.md#finding) | I checked coverage of the visible residues and cyclotomic reduction in C992 v10. |
| [Finding](#finding) | [R2955 v1](Yin_R_G2955_v1.md#finding) | I checked the scope of the prime-power contraction in C992 v28. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked the earlier inspection of the common exponent bounds in C904 v309. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I confirmed coverage of prefix ranks and the analytic division in C904 v284. |
| [Finding](#finding) | [R2554 v1](Yin_R_G2554_v1.md#finding) | I confirmed coverage of the shift estimate for every allowed mass in C147 v310. |
| [Finding](#finding) | [R2957 v1](Yin_R_G2957_v1.md#finding) | I checked the earlier scope of (11) and the treatment of common zeros in C992 v27. |
| [Finding](#finding) | [R562 v1309](Yin_R_G0562_v1309.md#finding) | I checked the earlier inspection of signed representatives in C904 v10. |
| [Finding](#finding) | [R562 v1685](Yin_R_G0562_v1685.md#finding) | I checked the earlier inspection of the order index and Vandermonde bound in C904 v55. |
