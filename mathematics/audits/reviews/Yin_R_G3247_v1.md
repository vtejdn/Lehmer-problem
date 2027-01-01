---
author: Yin
---

# Independent review of affine degree reductions with denominator at most the trace degree

## Finding

I found no mathematical gap in the statement or the full argument of [C904 v349](../../claims/Yin_C_G0904_v349.md#statement).
For all sufficiently large $g$, the two displayed families exhaust the varying rules under the stated cube condition, $1\le h\le 2g-2$ and $D\le g$.
Every varying rule requires $D=g$.
The conclusions about monic integral factors hold even when specialization gives a rational output with nonintegral coefficients.

I completed this review at 2027-01-01T09:19 UTC as an isolated Codex reviewer for Sheng Yin with no role in developing or repairing the proof.
I checked the working file `mathematics/claims/Yin_C_G0904_v349.md` with SHA-256 `A6B37214664DB36DE23C09F37006CBD63E74EC99D5BCAC5BE52503D559E6A992`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
I then checked the applicable input decisions, review evidence and local source inspections.
I received no proof-development dialogue or author defense.

### The two reciprocal rules

C904 v348 applies to $H_c$ with $C=1$ since $e_s=(-1)^s c_s$ preserves the grid and the disk hypothesis covers the entire cube.
In its derivative case $g\mid D$ forces $D=g$.
In the other case $D\lambda/g$ is a nonzero integer of modulus at most one, so $D=g$ and $\lambda=\pm1$.
This gives (3) of v349.
For $j\ge2$ an index supporting $e_{g-1}$ would have to be at least $j(g-1)\ge2g-2$, with equality forbidden by (3), and $jg>h$ excludes $e_g$.

For $j=1$ put $N=h+1$.
Each $K_\pm$ is monic of degree $N$ since the reversed summand has degree at most $h$.
The grid and affinity survive addition and reversal.
For real cube inputs conjugation permutes the roots of $H_c$ with multiplicities.
Multiplying the displayed modulus comparisons in v349 gives $|X^hH_c(1/X)|\le |H_c(X)|$ outside the circle, where $H_c(X)\ne0$.
Multiplication by $X$ makes the comparison strict even for roots on the circle, excluding exterior zeros for both signs.

I checked the part of v348 through (11) needed for each varying $K_\pm$ with $N\le2g-1$.
The formal logarithm computes every positive power sum, including orders exceeding $N$.
At total degree at most $s$ with $s\ge1$, alternation of the monic $2T_s(t/2)$ at $s+1$ extrema bounds the diagonal coefficient of $t^s$ by $N/2$.
If its modulus exceeded $N/2$, subtracting that coefficient times the monic polynomial would force $s$ sign changes in degree at most $s-1$.
Averaging against $s$ independent signs at the vertices isolates the specified squarefree coefficient with multiplier $2^s$.
At the first index $q_0$ of maximal ratio $s_0/q_0$ only the linear term in the logarithm contributes at that degree.
The tests give $2^{s_0}\le 2g^2$ and $\binom{g}{s_0}\le g^2$, hence $s_0\le2$ eventually.
For $s_0=2$, the coefficient at order $2q_0$ is $q_0(U^2-2V)$ in the notation of v348.
Here $(g-1)/2\le |U|\le g$ and $|U^2-2V|\le g$, forcing a nonzero $V$ of size $O(g^2)$ below the grid minimum $\binom{g}{4}/g$.
This also excludes a missing index $2q_0$.
Thus $s_0=1$, $j'=q_0$ is the first varying index and $q\ge j's$ throughout.

The diagonal parameters in v348 have power sums bounded by $N/(2j')\le g/j'$ at every order.
For any finite list with bounded power sums, the generating series with exponents $r-1$ converges in the open disk and equals the sum of $m_b b/(1-bZ)$ over distinct nonzero entries $b$ with multiplicities $m_b$ near zero.
Clearing one denominator per distinct entry leaves a nonzero numerator at each $1/b$, so every entry has modulus at most one.
This argument also applies to the complex scaled roots below.

For the centered parameters the binomial shift preserves $DN_r\in\mathbb Z$ and gives $|S_r|\le g2^r$ in the notation of v348.
The estimate in (7) of v348 uses only these bounds and $|\beta|\le1/2$.
Indeed along a putative sequence with $g|\beta|^2\to\infty$ the first $n$ with $D|\beta|^n<1/2$ has $n=O(\log g)$ and $n^2/(g|\beta|^2)\to0$, since for $n\ge4$ one has $|\beta|^3\ge1/(2g)$.
The exponent in the relative error is at most $gx^2/(1-x)$ with $x=2n/(g|\beta|)$, so $N_n=\beta^n(1+o(1))$ contradicts the grid.
Consequently $S_1=O(\sqrt g)$, and the bounds $E_3=O(g^{3/2})$, $E_4=O(g^2)$ force $E_3=E_4=0$ on the grid.
The two normalized Newton identities for limit points of $(S_1/\sqrt g,E_2/g)$ force both entries to vanish, since a nonzero first entry $u$ would give $-u^4/9=0$.
Thus $E_2=o(g)$ also vanishes by the grid.

Through $\lfloor g/4\rfloor$ the induction bound $|E_r|/2^r=O(g^{3/2})$ for $r\ge3$ is below $\binom{g}{3}/(8g)$, giving $|\beta|\le5/(2g)$ as in (8) of v348.
At the remaining orders the disjoint sets of sizes $s_i$ in the logarithm have $r!/\prod_i s_i!$ ordered choices, so the exponential generating function identity is unchanged.
The shift changes only its linear logarithmic coefficient.
For $g/4<r\le g$ the two bounds $D|L_r|\le 8g\,2^{-r}$ and $D(r-1)!|\beta|^r\le ge(5/(2e))^r$ tend uniformly to zero.
Thus the grid forces all remaining $N_r$ to vanish and at most one shifted parameter survives.
This proves (5) of v349 uniformly for both signs.
For the original rule, $k=\pm1$ in v348 gives $g-1+\theta^2\le h/(2j)\le g-1$, with real $\theta$, forcing $\theta=0$, $j=1$ and $h=2g-2$.
The first sum has slope $-k(g-1)$, so the endpoint bounds force zero intercept and every root at each endpoint equals $-kt/2$.
The second sum has leading coefficient $g-1$ and equals $2g-2$ at both ends, giving $(g-1)(t^2-2)$.
Equality in the real-part estimate forces unit moduli and common real part $-kt/2$, recovering the derivative by conjugation and diagonal injectivity.
The upper bound $g-1$ in this comparison would fail for $N=2g-1$ and $j'=1$.

Reversal pairs indices $q,N-q$ up to sign, so every dependence occurs at an index at most $\lfloor N/2\rfloor\le g-1$.
This excludes $e_g$ and gives $M_g=0$ when $j'=1$.
Then (5) gives either $k=0$ with $gM_1=\pm1$ by the grid, or $k=\pm1$ with $\theta=0$ and $gM_1=\pm(g-1)$.
A constant rule or $j'>1$ contributes zero at index one.
The two scaled coefficients sum to $2\lambda$ because $K_++K_-=2XH_c$.
For $g\ge5$ both must equal $\lambda$, so both have $k=0$ and $M_{g-1}=0$.
The only possible index for $e_{g-1}$ in the first half was $g-1$.
Reversal and addition now prove (4).

### Divisibility on equal inputs

In the diagonal reversal $A$, a term $Z^n t^s$ has $n\ge js$.
The formal logarithm preserves this inequality, giving $\deg p_n\le\lfloor n/j\rfloor$.
For $d=\lfloor n/j\rfloor$ the expression $u^{jd}p_n(u^j+u^{-j})$ is a polynomial bounded by $h$ on the unit circle since the trace there belongs to $[-2,2]$.
The disk maximum principle and $jd\le n$ give $|u^np_n(u^j+u^{-j})|\le h$ for $0<|u|<1$.
Applying the power sum argument for each fixed $u$ bounds every $|u\alpha|$ by one.

After substitution in $W$, the powers of $u$ from $Z^nt^s$ range from $n-js$ to $n+js\le2h$.
At zero only the equality terms survive, giving $1+\lambda z^j$ since $\binom{g}{1}a_{j,1}=\lambda$.
For $|z|<1$ this value is nonzero and the scaled root bound excludes zeros for all other $u$ in the open disk.
For this fixed $z$ factor $W$ in $u$ using its actual degree $b\le2h$.
The reciprocal zeros have modulus at most one, so each coefficient of order $l\le b$ has modulus at most $\binom{b}{l}|W(0,z)|$ and higher coefficients vanish.
This covers degree loss and constant specializations.
Continuity of each polynomial coefficient in $z$ gives $W(u,\zeta)\equiv0$ in $u$ for every $\zeta$ with $1+\lambda\zeta^j=0$.

For $0<u<1$ the identity may therefore be evaluated at both $u$ and $1/u$, giving zeros $u\zeta$ and $u^{-1}\zeta$ of the same $A(Z,t)$.
Each list has $j$ distinct entries and the radii differ.
The product of the two divisors is $1+\lambda tZ^j+Z^{2j}$, forcing $2j\le h$ since $A(0,t)=1$.
Division is monic in $Z$ over $\mathbb Q[t]$, and infinitely many distinct values $t=u^j+u^{-j}$ annihilate each remainder coefficient.
The quotient has constant term one and degree at most $h-2j$ in $Z$.
Reversing at this bound gives a monic $G$ of degree $h-2j$ even if some roots are zero.
For every real $t$ in the interval its roots belong to the disk by (6).

### Dependence of the quotient and the converse checks

The weight $n-js$ adds under multiplication of monomials $Z^nt^s$.
In the formal inverse of the divisor every weight is nonnegative and its weight zero part is $(1+\lambda tZ^j)^{-1}$.
It cancels the weight zero part of $A$, so every term of $G^*$ involving $t$ satisfies $n>js$.
If $h=2j$ the quotient is already one.
Otherwise, assuming variation, take maximal $s/n$ and least $n$ at that ratio as in v349.
All products contributing at the maximal ratio require that ratio in every factor, so the first such coefficient $U$ contributes alone to $[t^s]p_n(G)=-nU$.
The real interval estimate gives $n|U|\le(h-2j)/2\le g-1-j$.

Since $n>js$ and $s\ge1$, both $(s+1)/(n+j)$ and $(s+1)/(n-j)$ exceed $s/n$.
Thus only $\lambda t Z^jG^*$ contributes to $[Z^{n+j}t^{s+1}]A$, giving $\lambda U\ne0$.
Affinity and (4) imply $2\le s+1\le g-2$ and $\lambda U=\binom{g}{s+1}a_{n+j,s+1}$.
The grid therefore gives $n|U|\ge2\binom{g}{2}/g=g-1$, a contradiction.
No denominator assumption on the quotient enters this step.

The restriction of $1,e_1,\ldots,e_g$ to equal inputs gives the independent polynomials $1,\binom{g}{1}t,\ldots,t^g$.
Consequently (6) with $G=B$ determines the entire rule, with $\epsilon=-\lambda$ and coefficient $\lambda X^j B(X)/g$ on $e_1$.
Each coefficient of $B$ occurs in that shifted polynomial, so the grid gives $B\in\mathbb Z[X]$.
Its disk property follows from any interval specialization.
Conversely in (2) the two values of $X^j$ have modulus one, including a repeated value at an endpoint, and multiplication by the given $B$ gives degree $h$ and preserves the grid and disk conditions.
In (1) every product of $s$ distinct traces occurs in $g-s$ summands with the same multiplier, which gives the grid and affinity.
The output is monic of degree $2g-2$ and both rules vary by their nonzero $e_1$ coefficients.
For $b$ distinct real trace values, differentiation retains $g-b$ roots by multiplicity and places one in each of the $b-1$ gaps by Rolle's theorem.
These account for the entire derivative even at $b=1$.
The quadratic lifts have unit modulus roots for either sign.

### Specialized factors and the record condition

The lift is monic with $2g$ roots summing to $e_1$ by the quadratic products.
For $\delta_l=\max(0,|\alpha_l|-1)$ one has $\sum_l\delta_l\le\prod_l(1+\delta_l)-1=\exp(\mu)-1$.
Thus $|e_1/g|\le2+(\exp(\mu)-1)/g<5/2$ under the strict hypothesis, also when $\mu=0$.
If a root of a monic integral divisor lies in the varying factor of (2), its $j$-th power $z$ is a nonzero algebraic integer satisfying $z+z^{-1}=\epsilon e_1/g$.
A rational $z$ is an integer and the two terms have the same sign, so $|z|\ge2$ would give at least $5/2$ in modulus.
For irrational $z$ the monic rational quadratic $T^2-(\epsilon e_1/g)T+1$ is minimal.
It divides a monic integer polynomial satisfied by $z$.
Clearing denominators in the two monic rational factors and taking primitive parts gives a primitive product by Gauss's lemma.
The original monic integer polynomial is primitive, so the rational scalar is $\pm1$ and the positive leading coefficients of both primitive parts are one.
Hence the trace is integral with absolute value at most two.
Both cases give $|z|=1$, and the roots from $B$ lie in the disk.
The monic integral divisor therefore has total logarithmic measure zero regardless of whether it meets both factors.
A constant rule has the same disk obstruction at every input.

The positive sign in (1) gives $X^{g-1}S_c'(X+X^{-1})/g$ by the product rule and the other sign substitutes $-X$.
C904 v28 applies with degree $g$ and order one whenever $\mu>0$.
In its contraction argument an interior inverse root exists since $\exp(\mu)>1$, and setting that coordinate to zero bounds the scaled measure by $(g-1)/g<1$.
The boundary estimate from Rolle's theorem gives the upper bound one on the polydisk by separate subharmonicity of the logarithmic measure.
Equality at the chosen interior point would force equality at zero in that coordinate.
Removing the scaling factor of modulus $\exp(-\mu)$ therefore gives strict contraction for the full monic output, with reflection preserving all moduli.
For any monic integral divisor over $\mathbb Q$ the quotient is also monic, hence has nonnegative logarithmic measure.
Additivity bounds the divisor's measure strictly below $\mu$.
A positive value would contradict (9) of C933 v35 since its degree is at most $2g-2$ and the minimum includes all integer competitors.
This uses no trace representation of the divisor and no integrality of the full output.

### Evidence and limits

I found the cited source evidence sufficient at these interfaces.
I accepted the polynomial factorization and maximum principle in the 14 May 2023 Sha23 notes, Theorem 6.33 and Corollaries 6.34 and 7.52, and the primitive product statement in Hun74, Lemma III.6.11, over $\mathbb Z$.
I used Smy08, arXiv math/0701397v2, sections 1–4, for $m=\log M$ with natural logarithms, the absolute leading coefficient and every root multiplicity.
I used the local inspections without conducting a new audit of the original source proofs.
The Chebyshev recurrence in C1010 v2 fixes the normalization and v348 proves the alternating sign estimate directly.
The earlier reviews of v348 cover its original degree range.
I verified the extension through (11) for $K_\pm$ separately.
This finding covers the intermediate Claim alone.
The argument leaves open whether strict records can have positive measures tending to zero and gives no classification for $D>g$.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v349 statement](../../claims/Yin_C_G0904_v349.md#statement) | I checked the uniform range of degrees and denominators, both classifications, their converses and the two factor conclusions. |
| [Finding](#finding) | [C904 v349 context](../../claims/Yin_C_G0904_v349.md#origin) | I checked the question left by the small first coefficient in v348. |
| [Finding](#finding) | [Reciprocal rules](../../claims/Yin_C_G0904_v349.md#symmetric) | I checked both signs, the extra degree in the intermediate estimates, the paired first coefficients and exclusion of the last two input coordinates. |
| [Finding](#finding) | [Diagonal divisibility](../../claims/Yin_C_G0904_v349.md#factor) | I checked the scaled power sums, boundary vanishing, both sets of roots, division over the polynomial ring and reversal with possible degree loss. |
| [Finding](#finding) | [Remaining coefficients](../../claims/Yin_C_G0904_v349.md#second) | I checked the strict weight inequality, the isolated shifted coefficient, the contradiction on the original grid, diagonal injectivity, integrality and the converse checks. |
| [Finding](#finding) | [Specialized divisors](../../claims/Yin_C_G0904_v349.md#measure) | I checked the strict trace bound, both arithmetic cases, the full derivative estimate, record minimality and the limits of the conclusions. |
| [Finding](#finding) | [C904 v348 statement](../../claims/Yin_C_G0904_v348.md#statement) | I applied the dichotomy at $C=1$ to the original rule and checked the grid and first varying index in (3) of v349. |
| [Finding](#finding) | [C904 v348 power sums](../../claims/Yin_C_G0904_v348.md#power) | I checked the formal identity at all orders and the two coefficient tests, including the univariate use for the quotient. |
| [Finding](#finding) | [C904 v348 degree ratio](../../claims/Yin_C_G0904_v348.md#slope) | I checked both exclusions for the reciprocal rules and the least index argument for the quotient. |
| [Finding](#finding) | [C904 v348 diagonal](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked the power sum formula and the pole argument for diagonal parameters and for complex scaled roots. |
| [Finding](#finding) | [C904 v348 centering](../../claims/Yin_C_G0904_v348.md#centering) | I checked the common grid, uniform relative error and initial vanishing using only the modulus bound after the diagonal step. |
| [Finding](#finding) | [C904 v348 intermediate orders](../../claims/Yin_C_G0904_v348.md#middle) | I checked the binomial comparison and the uniform bound on the centered mean. |
| [Finding](#finding) | [C904 v348 final orders](../../claims/Yin_C_G0904_v348.md#last) | I checked the disjoint coordinate count and both uniform estimates through order $g$ with numerator at most $2g$. |
| [Finding](#finding) | [C904 v348 factorization](../../claims/Yin_C_G0904_v348.md#equality) | I checked (11) before the final degree comparison and the derivative reconstruction within the original range. |
| [Finding](#finding) | [C904 v348 controls](../../claims/Yin_C_G0904_v348.md#controls) | I checked the degree, denominator and interval property for both signs of the normalized derivative. |
| [Finding](#finding) | [C904 v28 statement](../../claims/Yin_C_G0904_v28.md#statement) | I checked the contraction of the entire lifted first derivative for monic input of degree $g$ and positive total measure. |
| [Finding](#finding) | [C904 v28 contraction](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the boundary estimate, the strict interior test at order one and removal of the inverse root scaling. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I used (9) with $d=2g$ and checked that every smaller degree monic integral divisor with positive measure is a competitor. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the full logarithmic root formula and additivity for monic rational factors. |
| [Finding](#finding) | [Sha23 polynomial results](../literature/Sha23/readme.md#polynomials) | I checked the recorded statements from pages 54 and 88 for factorization with multiplicities and the disk maximum principle. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the recorded form of Lemma III.6.11 on pages 162–163 and its application to a monic rational minimal polynomial dividing a monic integral polynomial. |
| [Finding](#finding) | [C1010 v2 coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace lift and the interval convention in the input to v348. |
| [Finding](#finding) | [C1010 v2 recurrence](../../claims/Yin_C_G1010_v2.md#powers) | I checked the monic recurrence and alternating values on the trace interval. |
| [Finding](#finding) | [C934 v9 comparison](../../claims/Yin_C_G0934_v9.md#classification) | I distinguished the alternating Laurent average from the sign change proof in v348. |
| [Finding](#finding) | [R3242 v1](Yin_R_G3242_v1.md#finding) | I checked its coverage of v348 through (11) and the original degree comparison after forming my initial findings. |
| [Finding](#finding) | [R3243 v1](Yin_R_G3243_v1.md#finding) | I checked the matching mathematical revision of v348 and its coverage of the original dichotomy and derivative example. |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked its coverage of the full product contraction in v28 at the first derivative. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked its coverage of the minimum over all integer competitors in (9) of C933 v35. |
