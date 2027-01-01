---
author: Yin
---

# Independent review of the joint bound for divisible moments in C1028 v18

## Finding

At 2027-01-01T14:25 UTC I found **no mathematical gap** in (3), the full conjugate orbit bound (4) or its bounded height consequence.
I reviewed the entire working version of [C1028 v18](../../claims/Yin_C_G1028_v18.md#statement) for Sheng Yin as a separate agent in a fresh isolated context with no role in proof development.
The SHA-256 of all 15,640 bytes was `EC35BE4C4C66F5F9BFBA62A877497901439041D8DAA79EE4BA48CAB3FAC808B3`.
I formed my initial findings from the candidate and the mathematical arguments in the cited inputs before consulting prior decisions, source inspection findings or earlier proof reviews.
I then compared the relevant fixed decisions, passages, review bindings and evidence limits with the actual uses below.
This finding concerns the intermediate implication under the moment hypotheses.
The existence of such data for general strict records and the unrestricted Mahler measure problem remain open in this argument.

### Integrality, normalization and the logarithmic coefficient

At each $x$ the term with that pole in $f(x(1+t))$ is $(w_x/M)(1+t)/t$ and every other term is regular.
Thus the pair is nonzero and every pole is simple.
Expansion at zero gives the negative of the moment divided by $M$ in degree $j>0$.
The zero constant term and (1) suffice through degree $n$ after multiplication by the integral $D$, which exhausts $F$.
The finite maximum is one at each prime because $D$ is monic.
The archimedean logarithm of the maximum is $\log|D^\sigma|+\log^+|f^\sigma|$ off finitely many points.
The root formula includes the logarithm of the absolute leading coefficient and every multiplicity, and the singularities are integrable.
Each unit contributes its absolute height to the mean of $m(D^\sigma)$, giving exactly $H$.
Both complex embeddings in a conjugate pair count.
For the finite logarithms, integer ideal orders times $\log\mathrm N\mathfrak p$ scale under extension by relative ramification index times residue degree.
These products sum to the relative degree, as does the number of extensions of each complex embedding.
Division by the absolute field degree therefore preserves the product formula and the two joint heights through every finite enlargement.

Put $B=1+n/M$ and divide the whole function by $B$.
For $|x|\le1$ the kernel is $1/(1-x\bar z)$, and for $|x|>1$ it is $1-1/(1-z/x)$.
Splitting the scaled phases by real and imaginary parts and by signs on each list gives eight positive kernels at most, with mass at most $n/(MB)\le1$ each and a constant of modulus at most one.
The nonnegative real part gives $|1+K|\ge\max(1,|K|)$ on the regular boundary.
The numerator and denominator of $1+K$ after clearing the indicated denominators have no zeros in the open disk.
Applying centered Jensen to each gives mean log modulus $\log(1+K(0))\le\log 2$ for the quotient, including possible boundary poles.
Conjugating the circle parameter preserves its measure.
The sum of the nine moduli is bounded by nine times the product of their maxima with one.
Finally $\log^+|f^\sigma|\le\log B+\log^+|f^\sigma/B|$, giving (5) with coefficient **one** and additive constant $\log 9+8\log 2$.

### A presentation uniform in the field

I checked the one-variable box calculation with the actual joint height.
The exponential of the analytic Poisson integral of the log maximum has constant term $e^{L_\sigma}$ for the boundary mean $L_\sigma$.
Reflection of interior zeros and the integrable radial limit for boundary zeros give majorization of both log moduli.
The two divided series therefore have squared coefficient sums at most one each by integration on increasing radii.
The mass obtained by averaging both lists over embeddings has total at most two.

For the Gaussian shift lemma, splitting pairs by parity after the sum and difference change of variables gives the translate inequality by Cauchy–Schwarz and the arithmetic mean bound.
Perpendicular factors obey the parallelogram identity before that last bound.
Summing over cosets gives inclusion monotonicity even at unequal ranks by absolute convergence.
Applying it to the orthogonal image of two copies of the lattice gives $A_{\sqrt{2}s}(y)^2\ge A_s(y)$, hence the factor $256$ in the exponent per stage.
At most $\lceil2/\tau\rceil$ additions occur and summing the geometric weights over stages gives the choice with weighted mass at most $3\tau$.
For earlier removals the integrated loss is bounded by the sum of the masses times $\sqrt{2\log 2}\,16^{-(j-i)}$.
For later removals the distance inequality for translates excludes close pairs two or more stages apart.
The two possible nearby stages in each order cost at most $4\tau v$ in the square of the remaining mass $v$.
The other pairs have integrated contribution bounded by a constant times $\tau^2\sum_{a\ge1}4^a(15/16)^{256^{a-1}}$, including the last residual batch.
All sums of contributions are nonnegative.
Dividing the excess estimate by $4\tau$ and truncating at radius $\lceil10d s_j\rceil$ for $d=\lceil2/\tau\rceil$ loses only $O(\tau)$ since the omitted probability is at most $\tau/4$.
Averaging the truncated levels gives a nonempty shift set and the bound $C\tau s$ for every choice of at most $2s$ exterior indices, where $s$ is the size of the shift set.

Select the first independent rows before division.
Every earlier row is spanned by earlier retained rows, so division scales each rank $p$ minor on those rows by $e^{-pL_\sigma}$ at the embedding.
The finite determinant bound and product formula give mean log modulus at least $-pH$ for a fixed nonzero divided minor.
At full rank $2s$, at least $s$ retained indices lie outside the shift set.
Their mean squared row norms sum to at most $C\tau s$ for any $s$ of them, and each other mean is at most two.
The row norm bound and concavity give an upper bound $(s/2)\log(2C\tau)$, strictly below $-2sH$ for $\tau=c e^{-4H}$ with $2Cc<1$ and $0<c\le1/2$.
Signed maximal minors on a column basis and one additional column now give a relation over the given field involving both polynomials, since translates of either one alone are independent.
The divided column norms are at most one, giving projective coefficient height at most $pH\le2sH$ together with the finite bounds.
The shift dimension and log radius are $O(e^{4H})$, so counting the box gives $\log(2s)\le C_1e^{8H}$ with an absolute constant.

Under (2), $e^{8H}\le e^{-8C_0}\log\log u$.
Taking $C_1e^{-8C_0}\le1/8$ gives $s\le(\log u)^{1/8}$ and $k,\log(2R)=O(\sqrt{\log\log u})$.
Thus $s^2(1+W)=o(\log u)$ by $W\le H$, and $k\log(2kR)=O(\log\log u)$ gives the remaining subpower bound in (6).
A gap greater than $n$ separates the products in the cross-multiplied identity, so each occupied block presents the same quotient using both rows.
Restriction decreases or preserves every coefficient maximum.
Subtracting the common minimum gives distinct weights in $[0,sn]$ and lifts of size at most $R$ in each coordinate.
The system has positive rank because $f$ has poles.
Reducing free coordinates of an integral solution modulo the absolute pivot determinant $\Delta\le(kR)^k$ preserves integrality of the solved coordinates by the adjugate formula.
The pivot bound $k(kR)^k(sn+kR\Delta)$ and $n/M\le\log u$ give (7).

### Counting the exceptional parameters

Write $r$ for the number of short independent relations, $h_0=k-r$, $g=\gcd_i|v_i|$ and $D_0=2kR$.
Saturation gives a direct summand, so the character ring of $T$ over the algebraic closure is a Laurent polynomial ring in $h_0$ variables and has unique factorization.
The primitive vector $v/g$ parametrizes the image curve injectively, and the original parameter gives exactly $g$ preimages of each point.
The remaining relations generate a finite index subgroup of the full relation lattice together with the saturated prefix.
They cut out disjoint translates of the curve, since values on a basis of the full lattice then have bounded finite order and each attainable list defines one translate.

The saturated prefix has covolume at most the product of its chosen lengths.
Hence $\deg T\le 2^{k/2}\prod_{i\le r}\lambda_i$, with degree one for the empty prefix.
Appending a vector pairing to one with $v/g$ to a basis of the full relation lattice gives volume one and perpendicular distance $g/\|v\|_2$.
The Euclidean ball in the real span and its inscribed cube give $\prod_{i<k}\lambda_i\le k^{(k-1)/2}\|v\|_2/g$ by the successive minima bound.
For $k=1$ the empty product gives this directly.

After a monomial shift each row and each test has degree at most $D_0$.
The specialization of $V$ is nonzero, so every factor on $T$ specializes nontrivially.
One can define the finitely many geometric components over a single number field and apply the degree inequality to their projective closures, summing over distinct components of reducible equations and discarding components outside the torus.
Thus $\sum_Q\deg Q\le D_0\deg T$.
When $h_0=1$, a divisor is a point and a test nonzero modulo its ideal has no common zero with it.
Otherwise a proper test on $Q$ gives dimension at most $h_0-2$ at total cost at most $D_0\deg Q$.
For each remaining relation, containment preserves the degree and a proper cut costs at most $\sqrt k\lambda_i$ while decreasing dimension.
Induction on the remaining cuts bounds the total descendant degree of a component of dimension $t$ by its degree times the largest product of at most $t$ remaining costs.
A positive dimensional final component meeting the image curve would contain it, contradicting nonzero specialization of $Q$.
Consequently the parameters counted over all four tests per divisor number at most
$$
4gD_0^2\deg T\prod_{i=r+2}^{k-1}\sqrt{k}\lambda_i
\le 4D_0^2 2^{k/2} k^k\|v\|_2/\lambda_{r+1}.
$$
The omitted length exceeds $B_1$ and (6) absorbs every dimension factor, giving (8) even with varying $k$.

### Cancellation, approximation and one set of exponents

Every actual pole has a contributing $Q$ with $l>j$ by summing the order differences times the specialized multiplicities.
The Euler derivatives of orders zero through one less than the term count give an invertible Vandermonde system on distinct specialized exponents, so $l<s$.
A nonzero derivative divisible by $Q$ has a monomial quotient by additivity of coordinate widths.
Its translation preserves a finite support, so the quotient is scalar.
This gives constant pairing on the support, also true for the zero derivative.
For direction $v$ constant pairing would give a single nonzero monomial on specialization, impossible for the factors with a nonzero root.
The determinant solutions for the short relation matrix span its annihilator and have entries at most $B_1^r$, with coordinate vectors available at $r=0$.
Since $v$ lies in this span, one such $c$ has $Q\nmid\partial_c Q$.

Writing $V=Q^lV_0$ and $U=Q^jU_0$ on $T$, the first three tests restrict modulo $Q$ to $l!(\partial_vQ)^lV_0$, $l!(\partial_cQ)^lV_0$ and $j!(\partial_vQ)^jU_0$.
Off their zeros the specialized root is simple in $Q$ and both residual factors are nonzero, even for $j=0$.
The pole has order $l-j=1$, and its coefficient is $U_0/((\partial_vQ)V_0)=w_y/M$ at $y^v$.
The mixed derivatives in (9) have factorials $l!$ and $(l-1)!$ and the common nonzero factor $(\partial_cQ)^{l-1}$.
This gives exactly $Ml w_y^{-1}$ and proves the denominator in (11) is nonzero.

The cube subdivision into $\lceil e^{u^{2/3}}\rceil^k$ boxes gives one $q,a$ for all divisors with $\log q\le u^{2/3+o(1)}$.
The integral pairings of $a$ with short relations have modulus less than one, so both $a$ and $b=qv-Ma$ annihilate the saturated prefix.
For the expression in (9) after this substitution, the integral multipliers and the units $y,w_y$ bound its finite norms by the joint coefficient maxima.
At infinity, use the expression with $-M^{-1}\partial_b$.
Each term saves $u^{2/3}$ in its logarithm up to $\log(kR)$, and the other multipliers cost at most $(l-1)\log(1+kR\|c\|_\infty)$.
The exponent bound costs at most $sn h(y)\le s(\log u)u^{1/3}$ after averaging at a low point.
Thus a nonzero value would give $0\le -u^{2/3}+2sH+O(sk\log(2kB_1 R))+sn h(y)<0$ eventually.
This uses the original coefficients throughout.
Vanishing forces $\partial_bQ(y^v)=0$ by the mixed derivative formula.
When $Q\nmid\partial_bQ$, the fourth test $\partial_b^l V$ vanishes there and is nonzero modulo $Q$.
When $b=0$ every factor passes the divisibility test.

On a surviving divisor every support difference pairs with $qv$ to a multiple of $M$.
This holds for any representative in the character lattice and gives a union of full cosets for the single $N=M/\gcd(M,q)$.
Since $\log q\le u^{2/3+o(1)}$, we have $N\ge M e^{-u^{3/4}}\ge M^{1/2}$ eventually.
The first three tests put $G=S\setminus\mathcal X$ inside $E$ at every height.
The fourth test puts every low pole outside $\mathcal X$ in $S$.
There are at most $MWu^{-1/3}$ higher poles, giving $|S|\le n+Z\le Mu$ and $|E\setminus G|+|S\setminus G|\le3Z+MWu^{-1/3}\le Mu^{-1/4}$.
Each coset in $S$ lies entirely on a single chosen factor because the weight differences are divisible by $N$.
At every point of $G$ on that coset (9) applies with this same choice.
The orders and $c$ may depend on the factor, while differentiation and the substitution $y=\beta t$ only change coefficients at exponents from the one set $I$.
This proves the common support requirement of v17 with $|I|\le s$, $C=1$, $\eta=1/4$ and $\kappa=1/2$.

### The common subgroup and the final determinant

Write $s'=|I|$.
For each coset with prescribed values, the two lists of coefficients in (11) give a kernel vector of the $2s'$ column system.
Choosing a row basis, pivot minor and one free coordinate at a time gives a full kernel basis of signed minors.
At any prescribed point the denominator evaluation is nonzero on some basis vector because it is nonzero on the given vector.
Hence at least one minimal vanishing block of the expanded basis equations mixes the two lists.
The labels of the determinant terms are fixed for the coset and carry only signs and roots of unity.
For a minimal rational relation, normalizing by one root and grouping modulo a prime dividing the resulting order gives a polynomial of degree at most $p-1$ with nonzero constant coefficient.
The relative cyclotomic degree $p$ excludes repeated prime factors, and in degree $p-1$ all $p$ coefficients must occur.
This proves the all-pairs bound with coincidences allowed and involves no degree of the data field.

Using $k_0,k_1,Q_0,H_0$ of v17 with $s'$, each sum has at most $k_0$ terms and all sums together at most $k_1$.
Same-kind pairs and comparisons of two mixed pairs give at most $2k_1^4$ tests on a coset.
Every character of order above $H_0$ passes its specified translate test at most $NQ_0/H_0$ times.
The total discard is at most $Mu^{-5/4}$, leaving $G'$.
The exponent list lies in $(I-I)\cup((I-I)-(I-I))$ on every coset.
The common kernel $\Gamma$ of its characters of order at most $H_0$ therefore satisfies $\log(N/|\Gamma|)\le2(s')^4\log H_0\le u^{o(1)}$, since $\log k_1=O(s'\log(2s'))=o(\log u)$ and $\log Q_0\le k_0\log k_0$.
A surviving mixed pair selects an exponent $j_0\in I-I$.
Translation by $\xi\in\Gamma$ with the weight multiplied by $\xi^{j_0}$ multiplies every term in each minimal block by the same scalar.
This preserves all basis equations, hence also the actual complex relation, whose nonzero denominator forces agreement at each other prescribed point on that smaller coset.

Let $\xi$ now generate $\Gamma$, let $b_0=|I-I|\le s^2$, and write $P_0(T)=\prod_{a\in I-I}(T-\xi^a)$ for $Tw(y)=w(\xi y)$.
The characteristic polynomial of the inverse points is monic integral with unit constant term, so the first $n$ moments propagate in both directions.
Extending the field to contain $\xi$ preserves divisibility by the full ideal.
Reindexing gives the integral multiplier $P_0(\xi^j)$ on the $j$th moment.
The output on the original zero-extended weights has conjugate moduli at most $2^{b_0}$ and integral values.
A window of $b_0+1$ points in $G'$ gives zero by the character identity.
Inside $S$ a nonzero output therefore requires a rotated hole, and outside $S$ it requires a rotated point of $E\setminus G'$.
Its support $Y$ consists of units and satisfies $r'=|Y|\le3(b_0+1)Mu^{-1/4}$ and $\sum_Y h\le(b_0+1)W$ by rotation invariance.

If $r'\ge1$, testing indices $0,-1,\ldots,1-r'$ against $\prod_{z\in Y\setminus\{y\}}(X-z)$ makes the output at $y$ times the product of its differences divisible by $M$.
The product over $Y$ is nonzero and belongs to $M^{r'}\mathcal O_K$ in the enlarged field.
The difference product is a signed squared Vandermonde determinant.
The row at $\sigma y$ has norm at most $\sqrt{r'}\max(1,|\sigma y|)^{r'-1}$ before squaring.
Taking norms, averaging over embeddings and dividing by $r'$ gives
$$
u\le b_0\log 2+\log r'+2\sum_Y h
\le u-\tfrac14\log u+o(\log u),
$$
since $s^2(1+W)=o(\log u)$.
This also covers $r'=1$.
Thus the rotation equation holds everywhere, including on orbits with no surviving prescribed point.
Its monic recurrence of order $b_0$ makes any run of $b_0$ zeros force the whole cyclic orbit to vanish.
Counting cyclic windows gives at least $|\Gamma|/b_0\ge N\exp(-u^{o(1)})$ occupied points on the smaller orbit through every $x\in E$.
Together with the bound on $N$ this proves (3) uniformly, including prime powers.

### Full orbits and source limits

A nontorsion unit has degree $d\ge2$.
Distinct $M$th powers imply distinct $N$th powers for $N\mid M$, so the $d$ conjugates meet disjoint cosets of constant height $h(\alpha)$.
Under (2) each has at least $M^{1/4}$ occupied points.
Vou96 gives $W\ge M^{1/4}d h(\alpha)>2M^{1/4}/\log^3(3d)$, impossible since $d\le n\le M\log u$ and $W\le H$.
For $n\le M\log u$, failure of the height inequality and (5) give (4) with additive loss $C_0+\log9+8\log2$.
For larger $n$, $\log(1+n/M)>\log\log u$ suffices.
Exponentiating at bounded $W$ and absorbing the subtracted one gives $n\gg_W M(\log\log\log M)^{1/8}$, uniformly for a fixed upper bound on $W$.

At the ceiling $\log2$, the coefficient bounds $2\binom ji$ in each degree $j$ ensure attainment.
Below this ceiling a strict decrease forces a unit leading coefficient, no zero root and a unit constant coefficient.
A proper factorization would supply a lower degree positive measure competitor.
If a positive power of a root $\alpha$ reduced the degree, the relative norm $\gamma$ to $L=\mathbb Q(\alpha^M)$ for that exponent would be a unit of lower degree.
Equal moduli on each embedding fiber give $m(P_\gamma)=m(P_\alpha)/[L:\mathbb Q(\gamma)]>0$, contradicting strict decrease even at equality.
This verifies the orbit condition for all powers without any reciprocity assumption.
The moment configuration itself remains an additional hypothesis.

I found the local source evidence sufficient for these uses.
Den09 supplies the integral convention, Hay59 supplies the centered Jensen calculation with boundary zeros, and Smy08 supplies the degree divisor in absolute height.
The disputed height sentence in Den09 and the damaged general display in the electronic Hay59 text are unused.
I checked the local translate and rational relation arguments and the recorded RS17 passages and Eve99 attribution to Mann.
I accepted polynomial unique factorization, cyclotomic degrees, the AAS25 degree bounds, Hen02 Theorem 1.3 and Vou96 Corollary 2 at the cited statement and applicability scopes.
The later height and component selection arguments in AAS25 are unused.
I did not inspect the original publications anew, Mann's original proof, the underlying intersection theorems, Henk's proof or Voutier's determinant proof and numerical verification.

The mathematical bodies through the last prose newline with LF endings of v16 and v17 match the digests in R3337 and R3338 and in R3334 and R3335 respectively.
The same comparison for the common box, row and shift arguments agrees with R2861, R2221 and R2554.
For C147 v217, omitting only the added opening words “, with only simple poles” in memory recovers the digest in R1962.
I checked the unchanged width argument directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1028_v18.md#origin) | I identified the earlier geometric count and the rotation argument as the two inputs to the proposed implication. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v18.md#statement) | I checked (1) through (4), the uniform quantifiers, the single divisor for every occupied point and the bounded height consequence. |
| [Finding](#finding) | [Circle cost](../../claims/Yin_C_G1028_v18.md#cost) | I checked integrality, the joint height identity, boundary singularities and the coefficient one in (5). |
| [Finding](#finding) | [Common exponents](../../claims/Yin_C_G1028_v18.md#supports) | I checked the choice of the absolute constant, both scales in (6), the retained block and the lift in (7). |
| [Finding](#finding) | [Exceptional parameters](../../claims/Yin_C_G1028_v18.md#geometry) | I checked the count in growing dimension, all four tests, the residue in (9) and the height cutoff in the product formula. |
| [Finding](#finding) | [Weights on the cosets](../../claims/Yin_C_G1028_v18.md#profiles) | I checked (10), (11), the common support after differentiation and every hypothesis of the rotation argument. |
| [Finding](#finding) | [Orbit consequence](../../claims/Yin_C_G1028_v18.md#conclusion) | I checked degree preservation, both size ranges, the iterated logarithms and the limitation for strict records. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#statement) | I compared the former record, size and prime divisor assumptions with the present scope. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#circle) | I checked the two kernel formulas and the sign decomposition before changing the scale. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#box) | I checked the actual height input, separation by gaps and integral pivot construction with the new size bounds. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#torus) | I checked the saturated lattice, parameter fibers, covolume and product of successive minima. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#count) | I checked the degree induction, the omitted minimum, positive dimensional components and multiplicity of the parametrization. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#orders) | I checked nonzero specializations, Euler multiplicities, the bounded direction and the mixed derivatives. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#round) | I checked one simultaneous approximant, the two expressions at different places and the last test equation. |
| [Finding](#finding) | [C1028 v16](../../claims/Yin_C_G1028_v16.md#cosets) | I used the two inclusions in (11) up to the start of the record argument. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#statement) | I checked the two-sided moment recurrence, common exponent set, two error counts and height budget. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#relations) | I checked the basis of kernel vectors, label counts and existence of a mixed minimal sum. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#subgroup) | I checked the discarded fraction, common index and agreement with characters for arbitrary complex coefficients. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#operator) | I checked rotation of all moments, integrality, conjugate bounds and the support and height estimates. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#determinant) | I checked interpolation on the residual units and the squared Vandermonde bound after taking norms. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#occupancy) | I checked the recurrence on every occupied orbit and the stronger lower bound in terms of the original grid size. |
| [Finding](#finding) | [C1028 v17](../../claims/Yin_C_G1028_v17.md#orbit) | I checked disjoint translates and the total height contradiction for varying degrees. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#statement) | I checked the given pair convention in (1) for any number field. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the local weights, product formula and extension invariance. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree and norm identity (16) with ramification. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the coefficient maximum normalization and field scaling. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable construction at the actual joint height and the absolute support costs. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint torus and projective coefficient heights for pairs allowing common factors. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic division, prefix ranks and both estimates for maximal minors. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed relation on all rows from a column basis and one extra column. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked majorization and the radial square sum argument for complex coefficients. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1) and (2) for the averaged mass and every permitted set of row indices. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#affinity) | I checked overlap monotonicity and the change of Gaussian width in (3). |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#stages) | I checked removal of mass, the residual batch and the single choice in (6). |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the two estimates for pairs and the integrated excess in (7). |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked truncation, nonemptiness and the radius cost. |
| [Finding](#finding) | [C345 v924](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity and the translate inequality from Cauchy–Schwarz. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#proof) | I checked the use of polynomial unique factorization followed by inversion of variables. |
| [Finding](#finding) | [C147 v287](../../claims/Yin_C_G0147_v287.md#flag) | I checked the upper degree estimate in (2) for a saturated prefix. |
| [Finding](#finding) | [C147 v217](../../claims/Yin_C_G0147_v217.md#direction) | I checked the constant pairing criterion including a zero derivative. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I checked the all-pairs order bound for minimal rational relations, including coincident roots. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict degree drops, irreducibility, units and the norm descent. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked the cited power argument in the opening paragraph for every positive exponent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the relative norm and the embedding multiplicities in (17) and (18). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum after removing zeros at zero. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the reported discrepancy in the degree normalization against the convention used here. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zero treatment in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient and division by degree in arXiv v2, Sections 1–4, pp. 322–327. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation and ideal norm convention in arXiv v5, Section 2, p. 4. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked the v3 evidence for Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3 on pp. 3–4 and 8. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#inputs) | I checked the v2 degree comparisons in Lemmes 2.2–2.3 and the degree part of Théorème 4.1 on pp. 5–6 and 8–9. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 in arXiv v1, p. 2, on the Euclidean ball in the real span. |
| [Finding](#finding) | [Eve99 in ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the published Section 2, pp. 46–48, at the recorded scope for Mann's homogeneous relation and its proof by grouping. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic degree formula in the notes of 12 April 2017, pp. 6–7. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the exact strict bound for total measure in the author manuscript, Section 1, Corollary 2, pp. 1 and 3–4. |
| [Finding](#finding) | [R3337](Yin_R_G3337_v1.md#finding) | I compared the v16 coverage of the torus, intersections, cancellation and approximation through the two inclusions. |
| [Finding](#finding) | [R3338](Yin_R_G3338_v1.md#finding) | I checked the v16 coverage of the common box, degree costs and exceptional set. |
| [Finding](#finding) | [R3334](Yin_R_G3334_v1.md#finding) | I compared the v17 coverage of the kernel basis, common subgroup, determinant and recurrence. |
| [Finding](#finding) | [R3335](Yin_R_G3335_v1.md#finding) | I checked the v17 scope for arbitrary quotient coefficients, occupied positions and the full orbit. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the reviewed v309 calculation of the common box and coefficient height. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the v284 row and minor inequalities. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the coverage of the shift lemma and the precise RS17 passages. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | I checked the recorded inspection of Hun74 III.6.11–14, pp. 162–164, for polynomial rings. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | I checked the v217 derivative argument and reconciled the opening qualification with the earlier digest. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the independent scope of the strict record and norm argument. |
