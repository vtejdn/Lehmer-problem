---
author: Yin
---

# Independent review of rational representatives for periodic data in C939 v2

## Finding

I found no mathematical gap in the implication from (1) to (2) or in the stated converse for families.
The rational representative is defined on the given group and its Fourier norm is bounded in terms of $M,D$ alone.

I reviewed the entire working [C939 v2](../../claims/Yin_C_G0939_v2.md#statement) for Sheng Yin at `2026-12-30T11:54` UTC.
Its SHA-256 was `5B195405D1809E30A788ED8B4EFE900EC70DB78942E8E74D4B8A23382E414615`.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessments withheld.
I then compared the relevant fixed decisions, earlier review scopes and local source evidence.
I used no development dialogue or author defense.

### Conjugate differences and the earlier representation

With the normalized transform, inversion bounds the supremum norm, products give convolution, and pullback along a surjection keeps every coefficient on the injected dual and gives zero elsewhere.
Every embedding of a subfield occurs equally often on passing to a finite extension in characteristic zero.
This also compares two fields containing the same values by passing to their compositum.

For $K\subset E$, fix a finite cyclotomic overfield and put $Y_\tau=f-\tau f$ for each automorphism.
The rational terms cancel, so $Y_\tau$ is integral.
Since right multiplication by $\tau$ permutes the automorphisms, the triangle inequality in the mean square gives $(\mathbb E_\sigma\|\sigma Y_\tau\|_A^2)^{1/2}\le 2M$.
This bound applies before any choice of centered residues.

I checked the change of hypothesis in C345 v981 against the actual induction of C939 v1.
For an integral input $F$ with root mean square at most $H$, inversion gives a conjugate mean square at most $H^2$ for each value.
Loxton's inequality on p. 82 supplies a common length cap since its lower bound tends to infinity with the length.
Zero permits the empty sum.
At a step of cap $k$, averaging gives a single unit class with conditional second moment at most $H^2$.
For any matching of rows to columns, its sums have product law at primes dividing the chosen divisor.
At each other prime, conditioning first on the matched unit sums leaves independent uniform rows, so each unmatched failure has probability $1/p$.
The conditional success probability $L_p$ lies in $[1-k^2/p,1]$.
Thus the density $L_p/\mathbb E L_p$ has second moment at most $1+4k^4/p^2$ for $p>2k^2$.
The product is bounded uniformly in the conductor, and Cauchy–Schwarz against independent matched sums costs at most a constant depending on $k$ times $H^k$.
The conjugated coefficient sets lie in a fixed finite union before rounding.
Inversion on the selected class recovers conjugated coefficients, whose finite levels identify the original labels bijectively.
The residual multiplier controls the new mean square, and grouping decreases the common cap even if a shorter individual list keeps its length.
On each graph part the finite coefficient levels have signed coset expansions by interpolation and the integer theorem of Sanders.
The fixed integral scalars expand in roots of unity and the graphs supply the characters.
These checks and the estimates below justify the signed representation under (3) in C345 v981 without any input from C939 v2.

On a common multiple of the periods each signed summand has norm one by character translation of a coset indicator.
Consequently $\|Y_\tau\|_A\le S(2M)$ on the original group for a uniform length bound $S$.
One automorphism has $\|\tau f\|_A\le M$, whence $\|f\|_A\le M+S(2M)$ and every conjugate has norm at most $M+2S(2M)$.
Centering $r$ changes it by integers and now bounds the house of $f(t)-r(t)$ by $M+2S(2M)+1/2$.
Loxton's house estimate applies here without any Fourier bound on the centered function.

### The offset, determinant and tolerance

In (5) subtraction of the integral summands puts $h-r$ in the ring of integers of $E_0$ by intersection.
The constant coordinate in the integral power basis takes integer values on that ring and fixes every rational.
The inverse Vandermonde matrix at the distinct primitive roots expresses the coordinate as a linear combination of embeddings with coefficient sum in absolute value depending only on the fixed conductor.
This proves (6) and covers the empty list.

The automorphisms indexed by the sampled sums fix $E_0$.
Double differencing removes $h$, kills the identity class and gives identical first vectors for repeated classes.
The rank is below $k$ at every nonfull position.
At a full position the two augmented determinants reduce by row subtraction and expansion in column zero to the two difference determinants with positive signs.
Their product with the $k$ coefficients gives (7), even when $h=0$.
With $\eta_0=\xi_0=1$, the test phase includes the trivial factor at index zero.
All ratios can lie in $\boldsymbol\mu_{D_1}$ only if each permutation sends zero to zero, since every other class is nonidentity.
Distinctness then forces the same unique permutation on each side for a matching list.
The signs multiply to one and the row and column congruences leave a fixed phase of modulus one.

Write $n=k+1$.
For every other pair, one offending prime power suffices by the Chinese remainder theorem.
At $p\mid D_1$ the offending character averages to zero on an additive translate with all sums automatically units.
Elsewhere the unconditioned average vanishes and discarding mass at most $n^2/p$ costs at most $n^2/(p-n^2)$.
The finitely many determinant terms therefore give the claimed squared modulus error.
The norm of the masked function is at most $R=2^{k(k+1)/2}k!(4C)^k$ by the subgroup tests.
For the polynomial $\sum_j a_j x^j$ distinguishing zero from the possible positive squared products, a norm bound is $B=\max(1,\sum_j |a_j|R^{2j})$.
Both the polynomial and $B$ are fixed before $P_0,D_1,N$.

In the finite iteration of Sanders's Lemma 10.2 the error after $i$ subtractions is at most $2^i(\epsilon_B+\eta)-\eta$.
The choices in C939 v1 keep it below the lemma's threshold through $\lceil 2B\rceil+1$ steps, each unfinished step costing at least $1/2$ in norm.
A zero rounded residual ends the iteration.
The bounded coset mass and continuity at the finitely many nodes thus give a sufficient tolerance before choosing $P_0$.
Taking $P_0$ large enough also for the conditioning and series estimates fixes $D_1$ using only the current induction data.
Multiplication of a test root by a $D_1$-th root changes only the phase.
The indicator descends isometrically, so Sanders's Theorem 1.1 applies on the quotient.

### Graphs, inversion and the original period

For $V_*=\mathcal L^k$, if the retention rule of C939 v1 stops at size $b_*$ among $B_1$ signed terms, the discarded sum in each fiber has support at most $k!+\sum_{\rm retained} b_i$ and Fourier support at most $B_1|V_*|/b_*$.
Their product is strictly below $|V_*|$, so Parseval and Cauchy–Schwarz force that sum to vanish.
The retained sizes are bounded by the finite recurrence, and summing the retained terms over the fiber and dividing by $k!$ bounds $\|E_1\|_A$.
The empty case gives $E_1=0$.

On a projection $t=c+\ell j$ with $\ell\mid m$, a point above $c$, a direction above $\ell$ and the vertical subgroup give all graphs.
A lifted component $u v^j$ with $u,v\in\boldsymbol\mu_N$ has period dividing $mN/\ell$ in $j$.
An $\ell$-th root of $v$ in $\boldsymbol\mu_{mN}$ extends it up to a constant as a character on $G'$.
Domain and pairwise tuple equality tests are cosets or empty, so their Boolean partition has bounded size and indicator norms.
A tuple of net weight one on a part supplies all $k$ classes there.

For every unit $u$ modulo $D_1$ there are lifts modulo $N$ by the Chinese remainder theorem.
They act identically on the coefficients, including $h$, so the displayed linear system holds also off the part by zero extension.
Character extension gives $\|b_i\|_A\le C\|B_0\|_A$.
For a ratio of distinct classes, including one involving index zero, the uniform additive law on $su\bmod D_1$ averages its powers to zero on the part.
The sum of $s$ independent lifts agrees with that law locally at primes dividing $D_1$.
At every other prime, lifts above residues modulo $p$ stay uniform and each nonconstant character modulo $p$ has expectation $(-1/(p-1))^s$.
Inversion and telescoping give total absolute mass error at most $\sum_{p>P_0}(p-1)^{1-s}\le 2(P_0-1)^{2-s}$ for $s\ge3$.
The character extensions turn this into the asserted Fourier estimate after multiplication by $B_0$.

In each nonzero path product the indicator occurs effectively once by idempotence.
At least $s/n^2$ factors use one ordered pair, and all remaining averages have norm at most one before restriction.
Hence for $s\ge3n^2$ each entry of $V^s$ has norm at most $2\|B_0\|_A n^s(P_0-1)^{2-s/n^2}$.
The imposed threshold gives ratio $n(P_0-1)^{-1/n^2}<1$, and the earlier powers cost at most a finite sum of $n^s\|B_0\|_A$ for positive $s$.
The inverse follows by multiplication of partial sums, uniformly in $u,N,m,h$.
The same estimates with the unaugmented size justify the earlier coefficient recovery.

The zeroth coordinates sum to the pullback of $\sigma_u(E_1h)$ because the prescribed $h$ on $G$ is unchanged by the graph choices.
All embeddings of $E_0$ occur by restriction.
Isometry of pullback thus bounds all the conjugate norms on $G$, and (6) gives the rational lift on the full positions.
On the complement, absorbing the identity class preserves integrality relative to the restricted $r$.
Grouping the remaining classes gives at most $k-1$ root terms whose coefficients are nonzero sums of at most $k$ members of $\mathcal C\boldsymbol\mu_{D_1}$.
The new field parameter $D_1$ and the increased norm bound are controlled by the preceding data.
Induction on the cap and addition take place on $G$, including when $m=1$ or there are too few classes for a full position.

### Divisibility and ramification

For the auxiliary test, integrality of $A(t)/a$ is unchanged in every overfield.
With $D_2$ as given, remove $p\mid N/D_2$.
For $p^2\mid N$ the first $p$ powers of $\zeta_N$ span the integer ring over the smaller ring by the power relation and are independent by the degree ratio.
For $p^2\nmid N$, the inequality $p>s$ leaves a missing component among the $p$ powers of $\zeta_p$.
The remaining $p-1$ powers span since the missing power is minus their sum and the two relatively prime orders generate all the roots.
The degree ratio again proves independence.
In either basis membership in $a\mathcal O$ is coefficientwise, even for $p\mid a$.
Factoring the common root leaves ratios unchanged within each coefficient, and distinct groups modulo $\boldsymbol\mu_{N/p}$ cannot merge modulo $\boldsymbol\mu_{D_2}$.
Induction ends with one possible class at $N=D_2$.
The converse follows by addition.

On a common period the active domains and all phase ratio tests are cosets or empty.
There are at most $s+\binom{s}{2}D_2$ tests, and their answers fix every group sum up to a unit.
Thus only the choice of cells depends on $a$, and the indicator pulls back from the original group.
An identically empty presentation or modulus one gives the constant indicator one.

### Relative trace and norm

For a primitive element of $K$, the finitely many coefficients of its minimal polynomial over $E$ lie together in some finite cyclotomic $F_0$.
A factorization over $F_0$ would persist over $E$, so $[K F_0:F_0]=b$.
Over each embedding of $F_0$ the transformed polynomial has $b$ distinct roots, giving exactly the extensions used in the trace and norm.
Restriction to $K$ repeats its embeddings equally often.

The trace of $f-r$ is integral.
Squaring the triangle bound on the trace costs a factor $b$ times the sum of the squared norms over those extensions.
Averaging therefore gives at most $b^2 M^2$ by monotonicity of probability moments.
The cyclotomic conclusion applied to $br$ gives $c=br-q_0$ integral over $\mathbb Z$ and rational, hence integer valued.
Now $X=c+b(f-r)$ is integral and the $L^{2b}$ norm over embeddings of $\|\sigma X-j\|_A$ is at most $bM+\|q_0\|_A+b-1$.
For the norm of $X-j$, submultiplicativity followed by the arithmetic–geometric mean inequality bounds the squared Fourier norm by the average of these $2b$-th powers over the $b$ extensions.
Averaging again proves the required mean square bound, uniformly for $1\le b\le D$.

If $b\mid c(t)-j$, the norm divided by $b^b$ is the norm of an algebraic integer.
Otherwise take a deficient prime $p$ as in (8) and one prime of a normal closure over $p$.
Divide its ideal valuation by its ramification index.
Every factor differs from $c(t)-j$ by an element of value at least $v_p(b)$, so each has exactly the smaller value $v_p(c(t)-j)$.
Their product has value strictly below $b v_p(b)$, proving failure of divisibility already in $F_0$.
This argument covers ramified primes, and for $b=1$ the only class is automatic.
The bounded indicators give $c_0$ by a sum with weights $0,\ldots,b-1$.
The displayed $q$ then has $q-r=(c_0-c)/b$ integral and the required norm.
Taking $K=\mathbb Q$ proves the family converse.

### Applicability and limits

In C992 v10 the roots of $P$ are algebraic units, so all power traces are rational integers by Galois invariance.
The lift condition gives $(E_j-t_j)/p$ integral and the embedded Fourier expansion permutes the frequencies, giving precisely $\sum_\xi|\sigma w_\xi|/p$.
Thus $pq$ has integer values and the specified residues on the given period, with no conclusion about minimal period, support, ideals or symmetry.
A logarithmic average alone supplies no moment bound in this argument.
This review establishes no existence of small trace lifts on shrinking records and gives no Task verdict.

I found the local source evidence sufficient for the stated uses and accepted the external statements at the indicated editions and passages.
I checked the local adaptations and did not reconsult the original publications or independently audit their proofs.
The earlier findings identify the inspected versions and qualifications.
I checked the common cap in the current C939 v1 text directly, including the clarification relevant to R2271.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C939 v2, motivation](../../claims/Yin_C_G0939_v2.md#origin) | I checked the role of the rational offset and the two uses of the identity class. |
| [Finding](#finding) | [C939 v2, statement](../../claims/Yin_C_G0939_v2.md#statement) | I checked (1), (2), the family quantifiers, the original period and the example. |
| [Finding](#finding) | [C939 v2, differences](../../claims/Yin_C_G0939_v2.md#mean) | I checked integrality, both norm bounds and the order of the two length arguments. |
| [Finding](#finding) | [C939 v2, induction](../../claims/Yin_C_G0939_v2.md#induction) | I checked the offset, the integral coordinate, (6), the base case and the parameter order. |
| [Finding](#finding) | [C939 v2, determinant](../../claims/Yin_C_G0939_v2.md#detector) | I checked rank, (7), the forced match at zero, conditioning, rounding and descent to the quotient. |
| [Finding](#finding) | [C939 v2, recovery](../../claims/Yin_C_G0939_v2.md#recover) | I checked the graphs, every unit class, the inverse series, descent of the offset and the complementary induction. |
| [Finding](#finding) | [C939 v2, divisibility](../../claims/Yin_C_G0939_v2.md#divisibility) | I checked both integral bases, ramification, the Boolean partition and uniformity in the modulus. |
| [Finding](#finding) | [C939 v2, relative extension](../../claims/Yin_C_G0939_v2.md#relative) | I checked the field degree, both moments, (8) and the rational correction. |
| [Finding](#finding) | [C345 v981, mean square](../../claims/Yin_C_G0345_v981.md#mean) | I checked (3) for integral differences and norm functions with arbitrary cyclotomic conductor. |
| [Finding](#finding) | [C345 v981, product law](../../claims/Yin_C_G0345_v981.md#matching) | I checked the density estimate, translated unit averages, coefficient recovery and the induction for (3). |
| [Finding](#finding) | [C939 v1, representation](../../claims/Yin_C_G0939_v1.md#statement) | I checked the precise conclusion on the integers, its norm consequence and the period convention. |
| [Finding](#finding) | [C939 v1, rounding](../../claims/Yin_C_G0939_v1.md#rounding) | I checked the iteration and the tolerance for the fixed set of squared products. |
| [Finding](#finding) | [C939 v1, parameters](../../claims/Yin_C_G0939_v1.md#induction) | I checked the induction for finite coefficient sets used in C345 v981. |
| [Finding](#finding) | [C939 v1, determinant](../../claims/Yin_C_G0939_v1.md#detector) | I checked the prime power calculation and its use with an augmented index set. |
| [Finding](#finding) | [C939 v1, fibers](../../claims/Yin_C_G0939_v1.md#fibres) | I checked signed cancellation, bounded projections, graph lifts and equality tests. |
| [Finding](#finding) | [C939 v1, averages](../../claims/Yin_C_G0939_v1.md#averages) | I checked the mass estimate (7) for arbitrary prime powers and its translated version. |
| [Finding](#finding) | [C939 v1, inverse](../../claims/Yin_C_G0939_v1.md#coefficients) | I checked the repeated pair estimate and the places where finite range is needed. |
| [Finding](#finding) | [C939 v1, complement](../../claims/Yin_C_G0939_v1.md#descent) | I checked the common cap and the norm of the restricted function. |
| [Finding](#finding) | [L464 v7, iteration](../../ledger/Yin_L_G0464_v7.md#rounding) | I checked the first paragraph's error recurrence, termination and coefficient mass. |
| [Finding](#finding) | [C992 v10, example](../../claims/Yin_C_G0992_v10.md#statement) | I checked the trace lift in (1), the weights in (2) and the embedding convention only. |
| [Finding](#finding) | [San20 U001, normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I used the normalized transform and dual sum of arXiv v5, Section 1. |
| [Finding](#finding) | [San20 U001, Lemma 10.2](../literature/San20/Yin_U001.md#near-integer-iteration) | I checked the hypotheses, error, mass and norm drop on pp. 38 and 43–44 of arXiv v5 as recorded. |
| [Finding](#finding) | [San20 U001, Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | I used the uniform integer coset representation on finite abelian groups in arXiv v5, pp. 1–2. |
| [Finding](#finding) | [Lox72 U001, length](../literature/Lox72/Yin_U001.md#normalizations) | I checked the unrestricted count, zero and equal multiplicities in the published edition, pp. 69–70. |
| [Finding](#finding) | [Lox72 U001, bounds](../literature/Lox72/Yin_U001.md#mean-square) | I used the house bound on p. 69 and the stronger conjugate mean square bound on p. 82 for C345 v981. |
| [Finding](#finding) | [Bel17 U001, integer ring](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the general ring equality on p. 7 of the 2017 notes for the coordinate and both relative bases. |
| [Finding](#finding) | [Mil22 U001, degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10 on pp. 83–84 for the unit action and degree ratios. |
| [Finding](#finding) | [Mil22, splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, orbit sizes and embedding counts against the Kea Books edition, Chapters 2–3. |
| [Finding](#finding) | [Mil22, primitive element](../literature/Mil22/readme.md#simple-extension) | I used Theorem 5.1 on p. 78 for a single generator of the finite extension in characteristic zero. |
| [Finding](#finding) | [BGH21 U001, valuation](../literature/BGH21/Yin_U001.md#normalization) | I checked division by the ramification index in the convention of arXiv v5, Section 2. |
| [Finding](#finding) | [C939 v1, decision](../../claims/Yin_C_G0939_v1.md#decision-cyclotomic-periods) | I checked which proof sections the decision selects and the clarification of the common cap. |
| [Finding](#finding) | [C345 v981, decision](../../claims/Yin_C_G0345_v981.md#decision-simultaneous-mean-square) | I checked that the selected proof includes the mean square representation and product estimate. |
| [Finding](#finding) | [C992 v10, decision](../../claims/Yin_C_G0992_v10.md#decision-integral-weights) | I identified the version of the trace example without adopting the resultant conclusions. |
| [Finding](#finding) | [R2271 v1, scope](Yin_R_G2271_v1.md#finding) | I compared the qualification about the common cap with the present descent in C939 v1. |
| [Finding](#finding) | [R2272 v1, scope](Yin_R_G2272_v1.md#finding) | I compared the period and complementary induction scopes for C939 v1. |
| [Finding](#finding) | [R2275 v1, scope](Yin_R_G2275_v1.md#finding) | I compared the length and matched product checks for C345 v981 with the cited sections. |
| [Finding](#finding) | [R2871 v1, scope](Yin_R_G2871_v1.md#finding) | I compared only the integer trace, period and Fourier conventions for the example. |
| [Finding](#finding) | [T1 v1, context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the continuation cited in the origin paragraph only. |
| [Finding](#finding) | [T2 v1, context](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original unrestricted question to delimit the scope of this intermediate result. |
