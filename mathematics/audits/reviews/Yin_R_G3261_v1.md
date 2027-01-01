---
author: Yin
---

# Independent review of affine trace rules below the second binomial coefficient

## Finding

At 2027-01-01T09:54 UTC I independently reviewed the entire mathematical statement and argument of [C904 v350](../../claims/Yin_C_G0904_v350.md#statement) for Sheng Yin (Yin).
The SHA-256 of the complete working file was `C2E74F9E9504D37851EE7A45785D186D34A1E202E1D52F201922CF122C7FC427`.
I worked in a separate context as the delegated reviewing agent and took no part in developing the proof.
I formed my initial finding from the fixed candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I then checked the relevant input decisions, the local literature evidence and the earlier finding on trace differentiation.
I received no proof-development dialogue or author defense.

**I found no mathematical gap in the stated classification or its consequences for integral factors.**
The argument works uniformly for sufficiently large $g$ and all positive integers $D<B=\binom g2$.
The proof covers general rules up to degree $2g-2$ and rules with the specified reversal identity up to degree $2g-1$.
The comparisons with v348 and v349 respect their respective bounds $D\le Cg$ for fixed $C$ and $D\le g$.
I checked the estimates used beyond those bounds directly.

### The two coefficient tests

On equal inputs the coefficient of $t^s$ is $\binom gs A_s(X)$, so the diagonal detects each affine coordinate separately.
For the largest varying $s$, the polynomial $u^sH(X,u+u^{-1})$ has logarithmic mean zero in $X$ for every unit $u$, including specializations with boundary zeros.
Its bounded positive logarithmic part therefore bounds every section integral of the negative part.
Tonelli applied separately to both parts gives an integrable logarithm and permits reversal of the integrations.
Off the finite zero set of $A_s$, the leading coefficient in $u$ gives the lower bound $\log(\binom gs/D)+m(DA_s)$ after integration in $X$.
The nonzero integer polynomial $DA_s$ has nonnegative measure even if constant.
Unimodality excludes every largest index from $2$ through $g-2$, leaving the two high indices to be tested.

In a product in the formal logarithm every factor of positive series degree must attain the maximal ratio $\rho$ to contribute in total degree $r=\rho n$.
The diagonal coefficient of the power sum is thus $(-1)^r\sum_i\lambda_i^r/\rho$.
The monic polynomial taking $2\cos(r\theta)$ at $2\cos\theta$ alternates at $r+1$ points, so a coefficient exceeding $h/2$ in modulus would give at least $r$ zeros after leading-term cancellation in degree at most $r-1$.
When $r/\rho$ is nonintegral, no sum of supported indices can equal $r$, so the corresponding power sum of the parameters vanishes.
The bounds hold at every order, since the logarithm of the reversed monic polynomial encodes powers even above degree $h$.
Each distinct nonzero parameter gives a pole with residue equal to minus its multiplicity in the generating function, forcing $|\lambda_i|\le1$.

For $r\le g$, ordered disjoint blocks of sizes $s_i$ give exactly $r!/\prod_i s_i!$ contributions to the squarefree coefficient.
Averaging against the product of the first $r$ signs kills every other monomial of degree at most $r$ and multiplies this coefficient by $2^r$.
Division by $n=r/\rho$ gives (7), with the same support argument in nonintegral orders.

### Uniform control after shifting

The number of extensions of an $s$-set to an $r$-set is $\binom{g-s}{r-s}$, giving (8) and the integer constraint on $DN_r$.
For $D\le g^2$, along the proposed unbounded sequence $g|\beta|^2\to\infty$ the nonzero quantity $D|\beta|$ is at least one.
The minimal exponent $p$ is at most logarithmic in $g$.
For $p\ge6$ the bound $g|\beta|^2\ge 2^{-2/5}g^{1/5}$ dominates $p^2$, and the sequence assumption suffices for $p\le5$.
Thus the error exponent is $O(p^2/(g|\beta|^2))=o(1)$ by the geometric series and the bound $p!/(p-v)!\le p^v$.
Since $p^2/g\to0$, the normalized main term is $S_1^p/(p!\binom gp)=\beta^p(1+o(1))$.
This contradicts integrality through $0<D|N_p|<1$ and proves the uniform bound, which also holds at $\beta=0$.

On the circle of radius $g^{-1/2}$ the linear logarithmic term is bounded and the absolute tail is at most $4/(1-2/\sqrt g)$.
For $5\le r\le N=\lfloor g^{1/4}\rfloor$, the bound for $D|N_r|$ takes its maximum at $5$ for large $g$, giving $O(g^{-1/2})$.
The resulting zero coefficients identify the first $N$ power sums with those of the four padded parameters of the truncation.
Taking powers at the first four multiples of $\lfloor N/4\rfloor$ bounds the power sums of the rescaled parameters by $g$.
Newton's recurrence yields $|d_r|\le g^r$, and the four lower terms after division by the leading term sum in modulus to at most $15/16$ at radius $2g$ or larger.
Hence $|\alpha_i|\le2+o(1)$ and the bounded $E_3,E_4$ vanish because their nonzero sizes would be at least $\binom gr/D$.

The two numbers $g\eta_i$ have the same sum as the remaining $\alpha_i$ and their product differs by $E_2/(g-1)$.
Each lies within $O(g^{-1/2})$ of some $\alpha_i$, including when the two roots coincide.
Multiplication by $\exp(-kT)$ changes only the linear logarithmic term.
At each successive order $N<r\le g$ the new unknown enters the logarithmic coefficient with multiplier one in exponential generating function notation.
The two errors after multiplication by $D$ are bounded by $2g^4/(r2^r)$ and $2eg^2(5/(2e))^r$, respectively, using $\rho\le g$, $h<2g$ and $r\le g$.
Both bounds tend uniformly to zero since $5/2<e$ and $N$ grows faster than $\log g$.
Integrality closes the induction through $r=g$, leaving at most two parameters unequal to $k$.

For $k=0$, the strict inequality $D<B$ forces $M_2=0$ from $B|M_2|\le1$, and variation forces $M_1\ne0$.
For $k=\pm1$ the two exceptions change the mean by at most $4/g$.
Consequently $j=1/\rho$ is a positive integer, $q\ge js$ for every varying term and $a_{11}$ lies within $4/g$ of an integer.

### Boundary multiplicity and reciprocal rules

The inequality $q\ge js$ makes $W$ polynomial with $u$-degree at most $2h$ and constant term $F(z^j)$ in $u$.
The disk maximum principle applied to each scaled power sum and the pole test give $|u\alpha|\le1$ for every lifted root at nonzero interior $u$.
At zero the parameter bound suffices.
Factoring in $u$ for fixed interior $z$ bounds every coefficient by $2^{2h}|F(z^j)|$.
A lower order of vanishing than $l$ at any simple root of $1+\sigma z^j$ would contradict this bound along the radius.
Polynomial divisibility therefore holds for all $u$, allowing evaluation also at $1/u$.
The two sets of roots have radii $u$ and $1/u$ for $0<u<1$.
The coprime powers give $2jl\le h$, and monic division on infinitely many distinct traces gives (11) after reversal in the prescribed degrees, even with degree loss in the reversal of $H$.

Reciprocal pairing places a copy of every dependence at $q\le g-1$.
If any higher coordinate occurs, (5) and (10) therefore force the largest such index to be $g-1$, with $j=1$ and $h\ge2g-2$.
The degree of $F$ is exactly $g-1$, so $k=\pm1$ and exactly one exceptional slot in (9) is zero.
The middle term forces positive reversal sign in even degree.
In odd degree the root $-\tau$ is forced, and division of the reversal by $1+\tau Z$ preserves the denominator and every first possible coefficient at $q=s$.

After changing signs the repeated parameter is $-1$.
The divisor of multiplicity $g-2$ leaves a monic reciprocal quadratic whose middle coefficient is affine by comparison at index one.
The disk condition gives $|b|\le2(1-|a|)$.
Shifting the parameters by adding one leaves only $1-a$ and $1$ as possible nonzero entries, so $D(1-a)/B$ is integral.
This permits $a=1$ or $a<0$.

The polynomial in (14) is monic and affine and its diagonal lift agrees with (12), which determines the entire rule.
A trace root must belong to $[-2,2]$ because both roots of its lifted quadratic have modulus one and product one.
For $-1\le a<0$ the point $t_*=b/(1-a)$ is strictly interior, including at $a=-1$.
For each chosen real $s$ a separate positive scale fits all translated entries into the cube, so (15) must have only real roots for every $s$.
Strict interlacing twice gives a simple real zero $r$ of $Q_0'$ with $Q_0''(r)/Q_0(r)<0$.
The residue of $\phi$ there is positive, making its imaginary part negative just above $r$ and positive far up the ray by the slope $1/(1-a)$.
There are no poles along the open ray.
A crossing gives a real $s$ and a nonreal root of (15), excluding negative $a$.

Thus $a=1$ and $b=0$.
Undoing the sign change gives (2), whose $e_s$ coefficient for $1\le s<g$ is $(-\epsilon)^s(g-s)X^s(X^2+1)^{g-1-s}/g$.
The first coefficient forces $g\mid D$.
Differentiation retains the interval by multiplicities and interlacing, and multiplication by $X+\tau$ preserves the disk and gives sign $\tau$.

### Recovering the original rule

The modulus comparison for $K_\tau$ uses conjugation of the root multiset and the strict extra factor $|X|>1$.
Both polynomials remain monic of degree $h+1$ even when $H_c(0)=0$.
Their sum recovers $2XH_c$.
If just one uses a higher coordinate, the mean rule contributes at most $1/g$ in modulus at index one by $m(gA_1)\le0$ when that coefficient is nonzero.
The modulus of the average is between $1/2-1/g$ and $1/2$, contradicting the distance bound for $g>10$.

If both use higher coordinates the negative sign forces degree $2g-1$ for both.
Matching trace signs recover (2).
Opposite signs cancel $a_{11}$, yet the coefficient of $e_{g-1}$ in the sum contains the factor $2X$ for odd $g$ and $2$ for even $g$ after removing $(-\epsilon)^{g-1}X^{g-1}/g$.
After division by $2X$ the respective indices are $g-1$ and $g$.
Both violate $q\ge2(g-1)$ since variation with $a_{11}=0$ forces $j\ge2$.
When both depend only on the mean, addition leaves only that dependence.

### Pencils, equality and factors

For a pencil $V=gA_1$ and the mean fills the interval, giving precisely the two integrality conditions and the interval test, including $V=0$.
For $V\ne0$ the bound $m(V)\le0$ gives $0<|\lambda|\le1$ and the grid gives $D\ge g$.
At equality in modulus (11) supplies a divisor of trace degree one, forcing a fixed quotient by additivity of degree in $t$.
Then $V=\lambda X^jL$ gives the stated grid for $L$, and all roots of the varying factor have modulus one throughout the interval, proving sufficiency with the disk condition on $L$.
At $D=g+1$ the example has $|e_1+1|\le2g+1$, specializes at $e_1=-1$ as claimed and has $|\lambda|=g/(g+1)$.

The normalized second derivative has coefficient multiplier $\binom{g-s}{2}/B$ before lifting.
The $e_{g-2}$ coefficient after lifting forces the full denominator $B$.
Two differentiations preserve the interval including repeated endpoints, and the degree $2g-4$ and higher dependence exclude every listed branch.
The example $Y^g+BY^2+1$ gives $Y^{g-2}+1$ after normalization.
For $g\ge5$ a nonreal trace gives an inverse pair with a root outside the circle, proving positive measure for that integral lift without a small-input hypothesis.

For $\mu<\log 2$ the total excess of root moduli over one, counting only positive excesses, is at most $\exp(\mu)-1<1$.
Thus the integer trace sum has $|e_1|\le2g$ and every mean rule agrees with a cube specialization.
For a positive strict record I checked v28 with degree $g$ and order one.
Its scaled lift has multiplicative measure at most one by the boundary derivative test and successive submean inequalities for the regularized logarithms followed by decreasing limits.
Setting an interior inverse-root coordinate to zero introduces the factor $-X(g-1)/g$ times the lower-degree scaled lift.
Equality at the chosen interior value would force equality at zero by the maximum principle, which this factor precludes.
Dividing by the product of inverse-root moduli and taking natural logarithms gives $m(R_+)<\mu$.
Changing $X$ to $-X$ preserves the measure and the odd extra factor contributes zero.
The complementary monic rational factor has nonnegative measure, so a monic integer divisor of degree at most $2g-1$ with positive measure would violate the strict record condition.

I used the cited local source inspections at statement and applicability depth and did not re-audit the original source proofs.
The logarithmic measure includes the leading coefficient and all multiplicities.
This finding covers the fixed intermediate proof only.
It gives no classification at $D=B$, no existence of a positive integral competitor and no Task verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v350 statement](../../claims/Yin_C_G0904_v350.md#statement) | I checked all degree ranges, the common denominator, the independent cube inputs and the two measure conclusions. |
| [Finding](#finding) | [C904 v350 largest index](../../claims/Yin_C_G0904_v350.md#index) | I checked uniqueness on the diagonal, both integration orders and the exclusion of intermediate largest indices. |
| [Finding](#finding) | [C904 v350 maximal ratio](../../claims/Yin_C_G0904_v350.md#ratio) | I checked arbitrary rational ratios, all power sums, disjoint supports and the independent sign bound. |
| [Finding](#finding) | [C904 v350 integer shift](../../claims/Yin_C_G0904_v350.md#shift) | I checked the uniform moment estimates through $\lfloor g^{1/4}\rfloor$ for $D\le g^2$. |
| [Finding](#finding) | [C904 v350 exceptional parameters](../../claims/Yin_C_G0904_v350.md#parameters) | I checked the quartic truncation, both quadratic roots, the induction through the last index and the strict denominator step. |
| [Finding](#finding) | [C904 v350 boundary divisor](../../claims/Yin_C_G0904_v350.md#boundary) | I checked polynomiality, zero exclusion, radial orders, reciprocal substitutions and reversal with multiplicity. |
| [Finding](#finding) | [C904 v350 reciprocal rules](../../claims/Yin_C_G0904_v350.md#reciprocal) | I checked both degree parities, the quotient, the sign change and the integrality restriction on the quadratic. |
| [Finding](#finding) | [C904 v350 derivative weight](../../claims/Yin_C_G0904_v350.md#weight) | I checked the trace lift, the quantifiers in the rescaling, the pole sign, the real crossing and both converses. |
| [Finding](#finding) | [C904 v350 two signs](../../claims/Yin_C_G0904_v350.md#general) | I checked the disk inequality, the mixed case and both parities for opposite trace signs. |
| [Finding](#finding) | [C904 v350 pencils](../../claims/Yin_C_G0904_v350.md#mean) | I checked constant rules, the leading coefficient, the fixed quotient, sufficiency and the example above the first threshold. |
| [Finding](#finding) | [C904 v350 second derivative](../../claims/Yin_C_G0904_v350.md#sharp) | I checked the least denominator, the repeated-root cases and the integral lift of positive measure. |
| [Finding](#finding) | [C904 v350 integral factors](../../claims/Yin_C_G0904_v350.md#records) | I checked the strict small-measure cutoff and the record argument for factors of rational outputs. |
| [Finding](#finding) | [C904 v348 trace coordinates](../../claims/Yin_C_G0904_v348.md#statement) | I checked the coefficient signs and the scope of the comparison at linear denominators. |
| [Finding](#finding) | [C904 v348 power sum tests](../../claims/Yin_C_G0904_v348.md#power) | I checked the formal identity, alternation constant and sign extraction at the enlarged output degree. |
| [Finding](#finding) | [C904 v348 earlier ratio estimate](../../claims/Yin_C_G0904_v348.md#slope) | I checked where the earlier exclusion of index two uses a linear bound on the denominator. |
| [Finding](#finding) | [C904 v348 equal inputs](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked the bounded power sums and the impossibility of cancellation at a repeated pole. |
| [Finding](#finding) | [C904 v348 shift formula](../../claims/Yin_C_G0904_v348.md#centering) | I checked the binomial normalization and the factorial estimate used in the new range. |
| [Finding](#finding) | [C904 v348 squarefree coefficients](../../claims/Yin_C_G0904_v348.md#last) | I checked the exponential generating function and the effect of translation on its logarithm. |
| [Finding](#finding) | [C904 v348 derivative examples](../../claims/Yin_C_G0904_v348.md#controls) | I checked both sign choices, the coefficient count and preservation of the interval. |
| [Finding](#finding) | [C904 v349 earlier classification](../../claims/Yin_C_G0904_v349.md#statement) | I compared the unit leading coefficient in the earlier pencil formula with the new example. |
| [Finding](#finding) | [C904 v349 diagonal factor](../../claims/Yin_C_G0904_v349.md#factor) | I checked the disk argument and the extension from simple to multiple zeros. |
| [Finding](#finding) | [C904 v349 reciprocal pair](../../claims/Yin_C_G0904_v349.md#symmetric) | I checked the construction of both signs independently of the earlier coefficient list. |
| [Finding](#finding) | [C904 v349 sum of moduli](../../claims/Yin_C_G0904_v349.md#measure) | I checked the product expansion and the revised threshold obtained from the integral trace sum. |
| [Finding](#finding) | [C1010 v7 leading coefficient](../../claims/Yin_C_G1010_v7.md#circle) | I checked the successive one-variable estimate used for the diagonal integral. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the degree bounds for all integer competitors in (9). |
| [Finding](#finding) | [C904 v28 contraction](../../claims/Yin_C_G0904_v28.md#statement) | I checked the first normalized derivative at positive measure for general monic trace inputs. |
| [Finding](#finding) | [C904 v28 inverse roots](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the scale factor, the boundary bound and the strict inequality on an interior slice. |
| [Finding](#finding) | [R562 v1645 earlier finding](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the recorded scope of the contraction argument after forming my own finding. |
| [Finding](#finding) | [Den09 v1 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in Section 1. |
| [Finding](#finding) | [Den09 v1 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading scalar, zero roots and roots on the circle. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the audited TIFR formula (1.2) after removing the monomial at the origin and allowing boundary zeros. |
| [Finding](#finding) | [Tao11 Tonelli theorem](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 of the preliminary edition for both nonnegative parts on the product of two probability circles. |
| [Finding](#finding) | [Sha23 polynomial facts](../literature/Sha23/readme.md#polynomials) | I checked factorization with multiplicities and the closed disk maximum bound from Theorem 6.33 and Corollaries 6.34 and 7.52 in the May 2023 notes. |
| [Finding](#finding) | [Mas12 Newton identities](../literature/Mas12/readme.md#newton-identity-selected-attribution) | I checked the sign convention in Problem 7(a) for attribution and verified the recurrence by logarithmic differentiation. |
