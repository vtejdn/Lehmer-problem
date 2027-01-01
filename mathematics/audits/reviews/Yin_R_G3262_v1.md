---
author: Yin
---

# Products in reduced trinomial fibers and the measure of every divisor

## Finding

At 2027-01-01T10:05 UTC I found no mathematical gap in the full statement and proof of [C1024 v6](../../claims/Yin_C_G1024_v6.md#statement).
Both pair polynomials have the asserted coefficients at the two ends, degrees, inversion signs and root sets.
The bounds in (3) and (4) hold with one existential constant for all the stated parameters, including coincident arguments and exponents with a common factor.
This finding concerns the intermediate Claim only and makes no Task decision.

Sheng Yin (Yin) is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the assigned object, digest, mathematical scope, review requirements and the main agent's startup facts.
The SHA-256 of the entire working file `mathematics/claims/Yin_C_G1024_v6.md` was `49AF58832946ACF7B19854172921D530786DCE03B2020DE1B181EEF4BC973EAC`.
I first formed findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories and subsequent text excluded.
The proof of v5 itself names the earlier decision and R1086 for its unit estimate.
I read the selected decisions, earlier findings, source evidence and the later norm passage in C231 only after forming those findings.
I used no development dialogue or author defense.

### Reduction and the fiber

A common root $s$ is nonzero.
Substituting $Z=W+1$ into $W-Z-ZW=0$ gives $W^2+W+1=0$ with $W=s^a$.
Hence $s^{3a}=1$, and the nonzero values of $B$ at both real possibilities exclude real common roots.
Complex conjugation preserves the gcd multiplicities and pairs $s$ with $1/s$, so every paired monic quadratic is reciprocal with constant term one.
This includes the empty product for $D=1$.
After clearing denominators and removing contents from $A,D$, Gauss's lemma makes the product of the resulting integral polynomials primitive.
The scalar relating it to primitive $B$ must be a sign, and monicity forces the two integral leading coefficients to have absolute value one.
Thus $A,D$ are integral, $A(0)=-1$, $B^*=DA^*$ and $\gcd(A,A^*)=1$.

Write $F_t=X^{b+1}A-tA^*$.
Its degree $n=2b+1-\deg D$ is odd, and its constant coefficient is $-t$, giving root product $t$.
For $t\ne0$ neither zero nor a zero of $A^*$ can be a root.
The identity $X^nF_t(1/X)=-tF_{1/t}(X)$ transports the full list with its multiplicities.
In a finite nonzero cycle, multiplication by the respective arguments gives $G(z^r)=G(w^r)=zw$.
Conversely any $z$ with $z^r=x$ gives $w=u/z$ with $w^r=u^r/x=y$, so both denominators are admissible and both cycle equations hold even for $x=y$.

### The two pair polynomials

The products before division are symmetric over $\mathbb Z[t]$ because permutations preserve the two collections of unordered positions.
In each homogeneous degree, $\prod_j e_j^{\lambda_j-\lambda_{j+1}}$ for the elementary symmetric polynomials has leading monomial $X_1^{\lambda_1}\cdots X_n^{\lambda_n}$ with coefficient one when the exponents decrease weakly and $\lambda_{n+1}=0$.
Successive subtraction terminates at fixed degree and expresses the product integrally in the coefficients of $F_t$.
The calculation in v1 thus works with the reduced degree and specializes even at a multiple root.

Put $k=n+\epsilon$ and $m=m_\epsilon$.
At infinity $G(X)/X^{b+1}$ tends to $-1$, so every pair product is $O_b(|t|^{2/(b+1)})$.
The number of possible $a$ for fixed $b$ is finite, and $2/(b+1)\le1/2<r$.
Hence $J_\epsilon(t)/t^{rm}$ tends to one.
Off the diagonal each index occurs $n-1$ times, and its own diagonal pair adds two occurrences when allowed.
Writing $q_{ij}=X_iX_j$ gives $\prod q_{ij}=t^k$ and
$$
 t^{-r}-q_{ij}^{-1}=-\frac{t^r-q_{ij}}{t^r q_{ij}},
 \qquad J_\epsilon(1/t)=(-1)^m t^{-rm-k}J_\epsilon(t).
$$
The leading term therefore forces exact order $k$ at zero with coefficient $(-1)^m$.
Division gives a monic polynomial in $\mathbb Z[t]$ of degree $rm-k=k(rn-2)/2$ and the asserted reversal with sign $(-1)^m$.
Its constant term excludes zero and makes every root an algebraic unit.
For nonzero $t$ the specialized product vanishes exactly when a permitted pair occurs.
A single position suffices on the diagonal of $P_1$, while an equal pair in $P_{-1}$ needs two occurrences in the fiber list.

### Applicability of the height bounds

The monic fiber over algebraic $u$ makes both arguments algebraic.
If $D(x)=0$, then every conjugate $\xi$ of $x$ has modulus one and $A^*(\xi)=\xi^{\deg A}\overline{A(\xi)}\ne0$.
Every embedding of $\mathbb Q(u)$ extends to the field of the triple, so every conjugate of $u$ has modulus one.
The unit property and the zero measure criterion force torsion.
The same calculation with $y$ shows that for nontorsion $u$ both original denominators are nonzero.
Cancellation therefore preserves precisely the equations needed from v3 through v5, with $N=r(2b+1)-2$ unchanged even if $n<2b+1$.

I checked the first inequality of (2) in each of v3 and v4.
In each contradiction sequence $brh(u)\to0$ since $N\ge br$.
Inversion at a finite place and dominance of the leading terms give units because $b+1>2/r$.
For a minimal subsum of length $s$ in small entries, the quotient heights eventually lie below $1/(16s^2)$.
In C904 v271 the reflected phase bound costs $2h$ in the logarithm series and at most $4h$ in passage to phases.
The two matrix estimates give the height coefficient $12+4=16$, and the large degree alternative would bound the rank defect by $(53/64)(1-1/s)<1$.
Merging two terms over their quotient field preserves minimality and the remaining height bounds.
This yields bounded degrees for all ratios in the subsum, so coefficient finiteness forces eventual torsion.
If $h(x^b)$ tended to zero on any subsequence, the product identities would make all main powers small.
At an embedding with $|u|\ne1$, the larger of the two weights normalized by $\log|u|$ is at least $r/2$.
Writing it as $s_0$, the weight $bs_0$ exceeds $as_0$, $1-s_0$, both weights $1-(a+1)s_0,1-(b+1)s_0$ and zero.
This contradicts sharing a weight within each minimal subsum.

For irrational $\rho$, the fixed separation of $a/b$ from one on a tail bounds $b|\log|x||$ and $b|\log|y||$ uniformly at every embedding.
The positive lower bound for $h(x^b)$ then gives a positive fraction with $|x^b|$ bounded away from one on the exterior.
On the base of v3 the nontrivial exponents with $(i,j)\ne(0,0)$ have normalized limit $i+\rho j\ne0$, and the extra coordinate $u^{2-r}$ is used only for $r\ne2$.
The rational base field phase estimate and Fejér approximation give product arclength.
In the dependent case raising the fixed torsion value to its order makes (5) valid at every embedding with coefficient one.
Removing the three short arcs and the exceptional logarithms leaves positive mass on the compact projection in the limit.
The nonsquare discriminant for $U\ne1$ and the coefficient comparison for $S\ne T$ permit elimination in both variables.
On a coordinate circle the finite parametrizations give a nonzero polynomial in the two squared moduli by the linear dimension bound after monic reduction.
Irrationality gives distinct exponents on substituting $M^\rho$, hence finitely many possible $M$ by Rolle's theorem, including the separately finite exceptional fibers.
Duplicating one coordinate at a time preserves positive intersection probability because a finite set on that slice contains every possible common value.
Independent opposite corners then give a fixed modulus on a set of positive measure.
The conjugated equation has the same nonzero constant part $U-1$ in the linear coefficient and a different leading coefficient.
Elimination for both pairs now makes three base entries algebraic over two generators, or two over one when $r=2$.
The resulting countable union of polynomial zero sets over the fixed countable field has measure zero, also with a free extra coordinate.

For rational $\rho=p/q$, a subsequence with bounded $b$ permits fixing $a,b$.
The resulting determinant restricts to a nonzero polynomial under $v=t^r$ by the bound on the roots for large $t$.
Bounded $r$ gives only finitely many products, and for $r\to\infty$ the distinct support exponents separate, contradicting the small subsum conclusion.
Thus $b\to\infty$.
The error powers with exponent $n'=qa-pb$ have vanishing height by $n'=o(b)$ away from one and by $\delta(1+\log(1/\delta))\to0$ at one, where $\delta=(b-a)/b$.
For $n'\ne0$ a fixed torsion relation gives $|n'j-i|h(x)=|i|h(u)$, forcing $n'j=i$ eventually and then $i=j=0$.
For $n'=0$ the removed common roots satisfy $t^{p+q}=-1$, so the positive main heights exclude these roots for both arguments.
The fixed Laurent determinant vanishes identically after the monomial substitution because each minimal subsum acquires one common monomial.
For $p<q$ and variable $R$ any repeated nonzero root of the main factor would force both $z-v=1$ and $qz=pv$, contradicting transcendence of $R=v^q/z^p$.
The constant case retains the simple real root above one, and at $p=q=1$ zero is simple and $R^{-1}-1\ne0$.
Coprimality and reduction at the simple zero give irreducibility for every positive substitution power.
The equal degrees then force proportionality in (9), and the leading coefficients stay nonzero at the original sample.
The root products force torsion with respective exponents $N$, $(a+b+1)r-2$ at the upper endpoint and $e br/q+r-2$ in the exact ratio case, all positive.
The common divisor signs cancel in the last case.

Each resulting interval carries one positive height constant for all the allowed triples and all $r$.
The endpoints zero and one are included, and the minimum over a finite subcover of $[0,1]$ is positive.
Only the height conclusions enter this step.

### Degree, upper height and all divisors

I checked the unconditional unit estimate of C855 v2 used in v5.
At a reciprocal endpoint the congruence modulo four gives an integral square root series by the scaled binomial expansion.
Preservation of all power degrees makes each list simple, and the distinct positive heights of the squares and fourth powers make the lists disjoint.
The shifted leading Hankel criterion gives infinitely many nonzero integer determinants.
The common disk comparison includes both powered endpoints of every root, and the contour bound applies to those same determinants.
For the unrotated germ, pairing opposite logarithms gives $0\le -t+Dt^2/2+10E_2$ at endpoint degree $D$, where $E_2$ sums the squares of the positive logarithms.
Taking $t=1/D$ gives $DE_2\ge1/20$ and hence squared raw norm at least $1/10$.
For the real root $\theta_0>1$ of $X^3-X-1$, the nonreciprocal endpoint gives at least $2\log\theta_0>2/5$ for the raw norm by the accepted Smyth bound.
In the ordinary norm descent the square sum changes by $e/f$ and the degree by $1/(ef)$, so the squared norm is multiplied by $1/f^2\le1$ at each strict degree drop.
The bound therefore holds at the actual degree of each power and of $u$.

In v5 let $c=b-a$, $Q=b/c$ and $\lambda=b\log R$ for the larger modulus after inversion.
The smaller modulus is at least $1/R$, giving $br|\log|\sigma u||\le2\lambda$.
The inequality $|1-X^{-c}|\le4e^{-2\lambda/3}$ gives $\lambda\le(3/2)\log(8Q)$ and, on $\lambda\ge s>0$, forces a nontorsion argument into the indicated phase arc after taking its $c$-th power.
For $s\ge18$ a nonempty event requires $Q\ge e^{2s/3}/8$.
For $1\le j<\lfloor e^{s/6}\rfloor$ the log moduli of $w^{cj}$ for each fixed nontorsion argument $w$ are then bounded in absolute value by $8s e^{-s/2}$ at every embedding.
The raw norm forces degree at least $e^{s/2}/(8\sqrt{10}\,s)>2$, so the phase bound gives squared mean at most $(48s+12\sqrt{10}\,s^2)e^{-s/2}\le49s^2e^{-s/2}$.
The normalized geometric sum has modulus above $1/2$ on the arc.
Its diagonal weight is at most $2e^{-s/6}$ and the off-diagonal weights sum to less than one.
Estimating each fixed argument over all embeddings before taking the union costs at most $2\cdot4$, also when the maximizer changes or the arguments agree.
Integrating the tail gives
$$
 \mathbb E\lambda^2\le18^2+32\cdot36+112\cdot128=15812<16000.
$$
Every conjugate of $u$ has the same number of extensions, so with $d=[\mathbb Q(u):\mathbb Q]$ the actual bounds are
$$
 \frac1{\sqrt{10}}\le d\sqrt{\mathbb E[(\log|\sigma u|)^2]}
 \le\frac{2d\sqrt{16000}}{br}.
$$
Thus $d\ge br/800>N/2000$ since $N\le7br/3$ and $7/6000<1/800$.
The mean logarithm of a unit is zero, so Cauchy–Schwarz gives $Nh(u)=N\mathbb E|\log|\sigma u||/2\le(7/3)\sqrt{16000}<300$.
These estimates use no house bound or lower bound for $Nh(u)$.

For $H=\prod_i p_i^{e_i}$ with distinct monic irreducible factors over $\mathbb Q$, Gauss's lemma gives integral $p_i$ and each $p_i(0)$ is a unit since $H$ divides a polynomial of constant coefficient $\pm1$.
There is no zero root.
Torsion factors are cyclotomic, and each other factor has a root $u_i$ satisfying (1) with degree $\deg p_i$.
The root formula gives $m(H)=\sum_i e_i(\deg p_i)h(u_i)$, so summing (3) gives precisely (4) with $d_+(H)$ counting the nontorsion degrees with multiplicity.
This includes the empty product and purely cyclotomic divisors with measure zero.
If $m(H)>0$, one summand has $\deg p_i>N/2000$, giving the strict gap.

For $a=1,b=3$ a common root would satisfy $s^3=1=s+1$, impossible.
In v1 the positive inverse branch of $-G$ increases from the real zero above one and the negative branch gives $v(s)=-G(-s)>0$ for $s\ge1$.
The difference $sX(v(s))-v(s)^r$ is positive at one and eventually negative since $sX(v(s))=O(v(s)^{1/2})$.
A crossing has $sX(v(s))>1$ and gives $X(v(s))\cdot(-s)=(-v(s))^r$ for odd $r$, with the two arguments of opposite sign.
For all parameters $B(1)=B^*(1)=-1$ gives the torsion example in $P_1$.
The proof supplies no representation of general positive measures by this family.

### Evidence and limits

I matched the SHA-256 digests recorded in R3252 through R3259 to the respective initial byte segments of v1, v3, v4 and v5 ending after 492, 342, 318 and 222 lines.
The selected decisions cover the inputs used here.
I also matched the bytes of C904 v271 through the final sentence and newline before its assessment history to the digest in R2177.
I checked the mathematical interfaces independently and compared the recorded findings at the scopes below.

I found the local source evidence sufficient for the uses in v6.
Smy08, arXiv:math/0701397v2, pages 322–323, gives the zero case and the height normalization with the leading coefficient, using the multiplicity clarification in U001.
The centered Jensen formula in Hay59 accounts for integrable boundary zeros in the root sum with the Haar probability convention of Den09.
Hun74, Lemma III.6.11, applies over both $\mathbb Z$ and the polynomial ring over a field in v4.
The attribution raised in R3256 is covered by the separate Hun74 check of Theorem III.6.15 cited in R3257 and the v4 decision.
I used the recorded Dim19 capacity and congruence inputs, BNZ22 shifted determinant criterion and Smy08 nonreciprocal estimate at the inspection scopes in R1086.
I did not reopen the original publications or independently audit their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1024_v6.md#origin) | I checked why common roots and individual factor degrees matter for the stated objective. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1024_v6.md#statement) | I checked all parameters, the cycle correspondence, the two position conventions and both sets of bounds. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1024_v6.md#cancellation) | I checked the reciprocal gcd, integral quotients, root product, reversal and lift in both directions. |
| [Finding](#finding) | [Integral polynomials](../../claims/Yin_C_G1024_v6.md#integrality) | I checked specialization with multiplicity, the two orders at zero, leading terms, reciprocal signs and root sets. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G1024_v6.md#uniform) | I checked the original denominators, both neighborhood arguments, compactness, degree and upper height. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G1024_v6.md#divisors) | I checked the degree sum with multiplicities, strict gap, torsion cases, real cycle and limits. |
| [Finding](#finding) | [Original fibers](../../claims/Yin_C_G1024_v1.md#statement) | I compared the coprimality and degree assumptions with those after cancellation. |
| [Finding](#finding) | [Symmetric products](../../claims/Yin_C_G1024_v1.md#fibers) | I checked the integral descent and the distinction between positions and values. |
| [Finding](#finding) | [Real cycle](../../claims/Yin_C_G1024_v1.md#trinomial) | I checked the inverse branch, crossing and sign at $a=1,b=3$ for odd $r$. |
| [Finding](#finding) | [Irrational ratios](../../claims/Yin_C_G1024_v3.md#statement) | I checked the first bound of (2) on one neighborhood for every allowed triple. |
| [Finding](#finding) | [Interior bounds](../../claims/Yin_C_G1024_v3.md#radial) | I checked inversion, the finite places and uniform control away from one. |
| [Finding](#finding) | [Main powers](../../claims/Yin_C_G1024_v3.md#powers) | I checked the small entries and the unique largest weight. |
| [Finding](#finding) | [Base phases](../../claims/Yin_C_G1024_v3.md#angles) | I checked both choices of base and the relation with coefficient one at every embedding. |
| [Finding](#finding) | [Limit projection](../../claims/Yin_C_G1024_v3.md#compact) | I checked the simultaneous restrictions and positive measure in the full base. |
| [Finding](#finding) | [Finite fibers](../../claims/Yin_C_G1024_v3.md#finite) | I checked the discriminant and the coefficient comparison in each variable. |
| [Finding](#finding) | [Coordinate circles](../../claims/Yin_C_G1024_v3.md#slices) | I checked finite parametrization, monic reduction, exceptional fibers and irrational exponents. |
| [Finding](#finding) | [Fixed modulus](../../claims/Yin_C_G1024_v3.md#constant) | I checked the conditional intersection argument and the independent corners. |
| [Finding](#finding) | [Final contradiction](../../claims/Yin_C_G1024_v3.md#rank) | I checked the two conjugated equations and the dimension count for both choices of $r$. |
| [Finding](#finding) | [Rational ratios](../../claims/Yin_C_G1024_v4.md#statement) | I checked the first bound of (2) including both endpoints and coincident arguments. |
| [Finding](#finding) | [Endpoint bounds](../../claims/Yin_C_G1024_v4.md#size) | I checked the logarithmic radial estimate used to control the small entries. |
| [Finding](#finding) | [Fixed equations](../../claims/Yin_C_G1024_v4.md#relations) | I checked the torsion relations, simultaneous substitution and determinant criterion. |
| [Finding](#finding) | [Bounded exponents](../../claims/Yin_C_G1024_v4.md#bounded) | I checked nonvanishing after specialization and both possibilities for $r$. |
| [Finding](#finding) | [Positive heights](../../claims/Yin_C_G1024_v4.md#weights) | I checked separation of the largest weight and the comparison of heights. |
| [Finding](#finding) | [Error powers](../../claims/Yin_C_G1024_v4.md#coordinates) | I checked both endpoint limits and independence after further extraction. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G1024_v4.md#elimination) | I checked the torsion divisor and the degrees and constants in (9). |
| [Finding](#finding) | [Simple zeros](../../claims/Yin_C_G1024_v4.md#irreducibility) | I checked coprimality, reduction at the simple zero and primitivity. |
| [Finding](#finding) | [Root products](../../claims/Yin_C_G1024_v4.md#products) | I checked specialization and the three positive torsion exponents. |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_G1024_v5.md#statement) | I checked the precise nontorsion domain and unconditional degree estimate (2). |
| [Finding](#finding) | [Original inversion](../../claims/Yin_C_G1024_v5.md#units) | I checked the simultaneous inversion and finite place comparison. |
| [Finding](#finding) | [Short arc](../../claims/Yin_C_G1024_v5.md#radial) | I checked the two moduli, logarithmic bound and nontorsion witness. |
| [Finding](#finding) | [Embedding estimates](../../claims/Yin_C_G1024_v5.md#inputs) | I checked the weight of each conjugate and the actual degree in (8) and (9). |
| [Finding](#finding) | [Power degrees](../../claims/Yin_C_G1024_v5.md#powers) | I checked the frequency range and the estimates in (10) and (11) even after a degree drop. |
| [Finding](#finding) | [Tail bound](../../claims/Yin_C_G1024_v5.md#tail) | I checked the diagonal and off-diagonal weights and the union over fixed arguments. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G1024_v5.md#degree) | I checked both integrals, the degree constant and the upper bound on the root mean square. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, degree factor, multiplicities and zero measure criterion. |
| [Finding](#finding) | [Hun74 on content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for the monic integral factors and the coefficient ring in v4. |
| [Finding](#finding) | [Hun74 on Eisenstein](../literature/Hun74/readme.md#eisenstein) | I checked the recorded attribution for the simple zero in v4. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the polynomial Bézout applications over fields. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I compared the place weights and the absolute height in v3 and v4. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I checked the kernel normalization for approximation in v3 and the finite sum in v5. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the common root convention in the determinant argument of v4. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked the complex factorization used for fixed exponents in v4. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability normalization. |
| [Finding](#finding) | [One variable formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation of the root sum and the attribution to Hay59. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the nonreciprocal algebraic integer bound at the norm endpoint. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#statement) | I checked the minimal subsum hypotheses and degree bound (2). |
| [Finding](#finding) | [Relative phase means](../../claims/Yin_C_G0904_v271.md#phases) | I checked the ordered pairs, reflection and constants in (3). |
| [Finding](#finding) | [Rank bound](../../claims/Yin_C_G0904_v271.md#rank) | I checked the two matrix costs for the coefficient field used in descent. |
| [Finding](#finding) | [Quotient fields](../../claims/Yin_C_G0904_v271.md#descent) | I checked the strict threshold and the preservation of minimality when merging terms. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked the height and product formulas used in the phase estimate. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#relative) | I compared the passage from characters to continuous tests only. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I checked part A for nontorsion units of arbitrary degree. |
| [Finding](#finding) | [Reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | I checked the unconditional slit estimate and the integral determinant argument through (SC15). |
| [Finding](#finding) | [Actual degree](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the embedding weights, both endpoints and the norm identity in (SC16) through (SC20). |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the common modulus of each fiber and the strict degree decrease. |
| [Finding](#finding) | [C858 v1](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | I checked the noncollision and shifted determinant input for the unrotated germ. |
| [Finding](#finding) | [C860 v2](../../claims/Yin_C_G0860_v2.md#statement) | I checked the domain of the original congruence modulo four. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the coverage of the unit estimate and the retained Dim19, BNZ22 and Smy08 source limits. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I matched the reviewed text and the coverage of (2) and (3). |
| [Finding](#finding) | [Original product decision](../../claims/Yin_C_G1024_v1.md#decision-products-of-two-points) | I checked the selection of the fiber argument and real cycle. |
| [Finding](#finding) | [R3252](Yin_R_G3252_v1.md#finding) | I compared the reviewed fiber and real branch with the uses in v6. |
| [Finding](#finding) | [R3253](Yin_R_G3253_v1.md#finding) | I checked coverage of specialization at multiple roots and the odd power example. |
| [Finding](#finding) | [Irrational ratio decision](../../claims/Yin_C_G1024_v3.md#decision-irrational-ratio-bounds) | I checked selection of the neighborhood height estimate. |
| [Finding](#finding) | [R3254](Yin_R_G3254_v1.md#finding) | I checked coverage of the invariant relation and the compact projection. |
| [Finding](#finding) | [R3255](Yin_R_G3255_v1.md#finding) | I checked coverage of the fixed modulus argument and both dimension counts. |
| [Finding](#finding) | [Rational ratio decision](../../claims/Yin_C_G1024_v4.md#decision-rational-ratio-bounds) | I checked selection of the height bound at both endpoints and the Eisenstein attribution. |
| [Finding](#finding) | [R3256](Yin_R_G3256_v1.md#finding) | I checked the endpoint scope and the attribution qualification. |
| [Finding](#finding) | [R3257](Yin_R_G3257_v1.md#finding) | I checked coverage of the simple zero and the cited attribution. |
| [Finding](#finding) | [Degree decision](../../claims/Yin_C_G1024_v5.md#decision-degree-without-a-logarithmic-loss) | I checked the adopted moment argument and its independence from the height lower bound. |
| [Finding](#finding) | [R3258](Yin_R_G3258_v1.md#finding) | I checked coverage of the raw unit norm and phase estimates. |
| [Finding](#finding) | [R3259](Yin_R_G3259_v1.md#finding) | I checked coverage of the two argument events, integration and degree comparison. |
