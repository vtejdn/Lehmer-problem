---
author: Yin
---

# Independent review of affine trace rules below the second derivative denominator

## Finding

At 2027-01-01T09:50 UTC I found no mathematical gap in the full statement and argument of [C904 v350](../../claims/Yin_C_G0904_v350.md#statement).
I reviewed the working file whose complete SHA-256 digest was `C2E74F9E9504D37851EE7A45785D186D34A1E202E1D52F201922CF122C7FC427`.
I worked as an isolated agent for Sheng Yin in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable fixed decisions, the relevant portions of their selected reviews and the cited source evidence.
No proposer discussion or author defense entered the review.
The earlier reviews concern their own inputs only.
This finding covers the intermediate classification, its sharpness example and its implications at actual records.
It makes no Task decision.

### Largest index and largest ratio

The independent cube hypothesis gives both the interval bound on equal inputs and the sign test on all vertices.
On the diagonal the functions $1,\binom gs t^s$ for $1\le s\le g$ separate the affine coefficients, including the constant.
For the largest varying index $s$, the polynomial $u^sH(X,u+u^{-1})$ has modulus bounded on the torus and logarithmic mean zero in $X$ for every unit $u$.
Its two logarithmic parts have equal finite section integrals bounded by a common constant.
Tonelli applied to each part justifies changing order even with circle zeros.
Outside the finite zero set of $A_s$, the leading coefficient in $u$ is $\binom gs A_s(X)$.
Its logarithm is integrable in $X$, and the root formula bounds the joint mean below by $\log(\binom gs/D)+m(DA_s)$.
The leading coefficient of the nonzero integer polynomial $DA_s$ has modulus at least one.
Thus (5) follows, and binomial symmetry and monotonicity exclude $2\le s\le g-2$ as the largest index for $D<B$.

Reversal in degree $h$ gives the product of $1-\alpha Z$ over all roots of $H_c$, including a factor one at each zero root.
The logarithm therefore computes every power sum even for orders above $h$.
At degree $\rho n$ each factor of positive index must attain the maximum ratio.
If $n=r/\rho$ is integral, extraction on the diagonal gives the factor $-n(-1)^{r-1}/r=(-1)^r/\rho$ in front of the parameter power sum.
For nonintegral $r/\rho$ every possible decomposition into supported sizes is excluded because the corresponding indices would sum to an integer.
The leading coefficient bound $h/2$ follows by subtracting the leading multiple of the monic $2T_r(t/2)$ and counting sign changes at its $r+1$ alternating extrema.
Bounded sums at all orders exclude each parameter of modulus greater than one, since its distinct denominator in the geometric series has nonzero multiplicity and cannot cancel.
For a squarefree monomial of size $r$, the ordered blocks contribute $r!/\prod_i s_i!$ choices.
The sign average isolates precisely that monomial in degree at most $r$ and contributes $2^r$.
Dividing by $n$ gives (7) for $r\le g$.
These arguments require no prior integrality of $1/\rho$.

### Uniform estimates with a quadratic bound on the denominator

A fixed retained set of size $s$ occurs in $\binom{g-s}{r-s}$ products under translation.
Dividing by $\binom gr$ gives (8) and preserves the denominator for every integer shift.
Along the proposed unbounded sequence $D|\beta|\ge1$, so $2\le p=O(\log g)$.
For $p\le5$ the ratio $p^2/(g|\beta|^2)$ tends to zero directly.
For $p\ge6$ minimality gives $g|\beta|^2\ge 2^{-2/5}g^{1/5}$, which suffices uniformly.
The factorial ratio for the terms of combined degree $v$ from higher powers is bounded by $p^v$.
Consequently the exponent in the relative error bound is $O(p^2/(g|\beta|^2))$ and the falling factorial divided by $g^p$ tends to one.
This gives a nonzero $DN_p$ of modulus less than one, proving the uniform bound on $g|\beta|^2$ by contradiction.

At radius $g^{-1/2}$ the linear logarithmic term and the absolute sum of the others are bounded independently of the rule.
Coefficient extraction and the binomial lower bound give $D|N_r|=O(g^2(r/\sqrt g)^r)$.
For $5\le r\le N=\lfloor g^{1/4}\rfloor$ the logarithmic derivative of the variable factor is $\log(r/\sqrt g)+1<0$ eventually.
The bound at five is $O(g^{-1/2})$, forcing all those coefficients to vanish.

The logarithms of the shifted product and its quartic truncation agree through $N$.
The first four power sums after raising $\alpha_i/2$ to $m_0=\lfloor N/4\rfloor$ thus have modulus at most $g$.
Newton's recurrence bounds the elementary coefficients by $g^r$, since each summand is bounded by $g^r$ and there are $r$ summands before division.
For modulus above $2g$ the four normalized trailing terms sum in modulus to less than one.
Taking $m_0$-th roots gives $|\alpha_i|\le2+o(1)$, as $\log g/m_0\to0$.
Then $E_3,E_4$ are bounded and their nonzero minimum sizes $\binom gr/D$ diverge.
For each scaled quadratic parameter $w=g\eta_i$, the product of its two distances from the remaining $\alpha_j$ is $|E_2|/(g-1)$.
This gives $g|\eta_i|\le2+o(1)$ even for a repeated root or a zero parameter.

Translation changes only the linear term in the logarithm of the exponential generating function through order $g$.
Once $N_3,\ldots,N_{r-1}$ vanish, the new degree $r$ term enters that logarithm with coefficient $N_r/r!$ in addition to the quadratic logarithm.
For $N<r\le g$, the two contributions to $D|N_r|$ are bounded by $2g^4/(r2^r)$ and $2eg^2(5/(2e))^r$, respectively, using $h\le2g-1$, $\rho\le g$ and $r/g\le1$.
Both vanish uniformly, so induction by integrality reaches $g$.
The degree of the shifted product counts the indices with $\lambda_i\ne k$.
This proves (9) for $D\le g^2$.

For $D<B$, the case $k=0$ gives $B|M_2|\le1$ and hence $M_2=0$.
Some ratio is attained, so $F$ is nonconstant and $0<|gM_1|\le1$ in this case.
For either unit shift the two exceptions give $|M_1-k|\le4/g$.
Thus $M_1\ne0$, $j=1/\rho$ is an integer and (10) places the first variation exactly at $j$.
This also gives the stated distance estimate for $a_{11}$, including a constant rule.
For fixed $C$, the inequality $Cg<B$ holds once $g>2C+1$.

### Complex traces and reciprocal symmetry

A monomial $Z^n t^s$ of the reversal produces powers of $u$ between $n-js$ and $n+js$ in $W$.
They range from zero to at most $2h$, and equality at the lower endpoint zero gives exactly $F(z^j)$.
The same lower bound on exponents makes $u^np_n(u^j+u^{-j})$ polynomial at zero.
On the unit circle its trace argument is real in the interval.
The maximum principle and the all-orders power sum test therefore bound every scaled root by one for each fixed $0<|u|<1$.
The factorization of $F$ covers $u=0$ as well.

For fixed interior $z$, the constant term in $u$ is nonzero and the normalized factors have parameters of modulus at most one.
The coefficient bound $2^{2h}|F(z^j)|$ holds also when degree drops.
At each simple zero $\zeta$ of $1+\sigma z^j$, a nonzero polynomial coefficient of vanishing order $d$ has modulus asymptotic to a positive constant times $(1-r)^d$ along $r\zeta$.
Thus $d\ge l$, proving divisibility with multiplicity in the polynomial ring.
This identity allows substitution of $1/u$ outside the disk.
For $0<u<1$ the two zero sets in $Z$ have radii $u$ and $1/u$, so both powers divide jointly.
Monic division over $\mathbb Q[t]$ has zero remainder at infinitely many distinct $t$.
Reversing the quotient in the prescribed degree $h-2jl$ preserves (11) even if $A$ has degree below $h$.

Reciprocity pairs indices $q,h-q$ and fixes the constant coefficient at $\tau$.
The largest trace index above one must therefore be $g-1$ by (5) and (10), with $j=1$ and $h$ equal to $2g-2$ or $2g-1$.
The nonzero $M_{g-1}$ and zero $M_g$ force precisely one zero among the two exceptional slots in (9).
The even middle coefficient forces positive symmetry.
In odd degree the root $-\tau$ permits division by $X+\tau$, whose reversal has sign $\tau$.
The inverse series of $1+\tau Z$ has integral coefficients and constant term one, so it preserves each coefficient at index $s$ of $e_s$ because all earlier ones vanish.
The quotient $J_c$ has positive symmetry, degree $2g-2$ and the same $F$.

Changing signs by $\epsilon=-k$ gives the repeated parameter $-1$.
Equation (11) removes $g-2$ reciprocal quadratics on the diagonal.
The remaining monic reciprocal quadratic has affine middle coefficient by (10) at index one.
Its roots give $2|a|+|b|\le2$ by the two endpoints.
The shifted parameters are now zeros together with $1-a$ and $1$, so (13) is exact.
For $0\le a<1$ the resulting integer lies strictly between zero and one.

### Negative weight and the two reversal signs

The polynomial (14) has leading coefficient $a+(1-a)=1$ and is affine in the elementary coordinates.
Its lift agrees with (12) on equal inputs, which determines every affine coefficient.
Each inverse pair in the disk has product one, so every trace root of $T_c$ is real in the interval.
If $a<0$, the center $t_*$ is strictly interior even at $a=-1$.
The scale $\delta$ may depend on the chosen real $s$, and division by $\delta^{g-1}$ gives exactly (15) for each $s$.
Two applications of the decreasing logarithmic derivative give simple interlacing and $Q_0''(r)/Q_0(r)<0$ at any zero of $Q_0'$.
The positive residue of $\phi$ there contributes a negative imaginary part of order $1/v$ on the upper vertical ray.
At infinity the imaginary part is $v/(1-a)+O(1)$.
All poles are real, so an interior crossing gives a real $s$ and a nonreal root of (15) where $Q_0'$ is nonzero.
This excludes $a<0$, leaving $a=1,b=0$.
Undoing the sign gives (2), and coprimality of $g-1$ and $g$ forces $g\mid D$.
The product rule, derivative interlacing with multiplicities and the $g-s$ omitted-index choices verify the converse at $D=g$ and every allowed multiple.
The extra factor in (3) has its root on the circle and the required reversal sign.

For general $h\le2g-2$, reversal in degree $h$ makes both $K_\tau$ monic of degree $h+1$ with the required symmetries even when $H_c(0)=0$.
Conjugation permutes the roots on real inputs, so the factorwise inequality gives strict domination by $XH_c$ outside the disk.
The sum recovers $2XH_c$.
If both polynomials depend only on the mean, the sum gives the same restriction on $H_c$.
If only one involves a higher index, the coefficient of $e_1$ at index one in the other polynomial has modulus at most $1/g$ by the leading coefficient bound on $gA_1$, or is zero.
The average has distance at least $(g-2)/(2g)$ from every integer, exceeding $4/g$ eventually.

If both involve higher indices, the negative symmetry forces $h=2g-2$.
Equal trace signs give (2).
Opposite signs cancel $a_{11}$, yet the $e_{g-1}$ coefficient in the sum retains the factor $2X$ for odd $g$ and $2$ for even $g$ after the stated common monomial is removed.
Dividing by $2X$ gives indices $g-1$ and $g$, respectively, in $H_c$.
Both are below the minimum $2g-2$ required by (10) for a varying rule with $a_{11}=0$.
The argument applies in either order of the signs.

### Pencils, equality and strict records

The mean covers $[-2,2]$ and $V=gA_1$, giving the exact two coefficient conditions and interval test, including $V=0$.
For $V\ne0$, (5) gives $D\ge g$ and $m(V)\le0$ bounds its nonzero leading coefficient by one in modulus.
The denominator forces $D\lambda/g$ integral.
At unit modulus $\lambda=\pm1$ and $g\mid D$.
Here $j=h-\deg V$ and (11) gives $2j\le h$.
Degrees in $t$ add over $\mathbb Q[X]$, so the quotient $L$ is fixed.
It is monic with roots in the disk and $V=\lambda X^jL$ gives the asserted coefficient condition.
Conversely this condition gives both required denominators, and the inverse pairs in $X^j$ have modulus one including at the endpoints.
At $D=g+1$ the displayed affine trace has modulus at most $(2g+1)/(g+1)<2$ on the cube, vanishes at $e_1=-1$ and yields $|\lambda|=g/(g+1)$.

For the second derivative the multiplier is $(g-s)(g-s-1)/(g(g-1))$ before lifting.
The $e_{g-2}$ coefficient after lifting is exactly a signed $X^{g-2}/B$, forcing least denominator $B$.
Twice counting the inherited multiplicities and one derivative root per gap proves the disk condition.
Degree $2g-4$ and dependence on $e_{g-2}$ exclude the classified forms for large $g$.
For $Y^g+BY^2+1$ the normalized derivative of order two is $Y^{g-2}+1$.
Its stated nonreal trace forces an exterior root in the monic integral lift.
This proves sharpness of the denominator restriction and makes no small-input or record assertion at equality.

For a monic integral input with $\mu<\log 2$, the root excesses sum to at most $\exp(\mu)-1<1$ by expansion of the product.
The lifted root sum $e_1$ is integral, so $|e_1|\le2g$ even when the individual traces are complex.
A pencil then coincides with its value on the constant tuple $e_1/g$.
Every monic factor has measure zero there.

I checked the contraction in C904 v28 with $m=g$ and $k=1$ for arbitrary complex traces.
In its notation the inverse roots satisfy $\prod_i|u_i|=\exp(-\mu)$ and the scaled polynomial at the selected point is $(\prod_i u_i)R_1$.
Homogenization in the fixed degree allows loss of leading terms because a factor at infinity contributes one to multiplicative measure.
For the submean inequality, the regularized log modulus in one parameter has nonnegative Laplacian $2\varepsilon^2|G'|^2/(|G|^2+\varepsilon^2)^2$.
Integration in the circle variable and decreasing passage under a common upper bound preserve the inequality, including zero specializations.
Interlacing gives boundary measure one, hence the successive disk bounds.
Positive $\mu$ supplies a coordinate strictly inside the disk.
At zero in that coordinate the multiplier of the lower-degree scaled polynomial is $-X(g-1)/g$, with measure strictly below one.
The submean inequality excludes an interior maximum of one since equality would propagate to each small circle and hence throughout the disk.
Removing the scaling gives $m(R_1)<\mu$.

Reflection preserves this estimate and $X+\tau$ contributes zero.
Every monic integral divisor over $\mathbb Q$ has a monic complementary factor of nonnegative logarithmic measure.
A positive divisor measure would thus be less than $\mu$ at degree at most $2g-1$, contradicting the strict minimum in C933 v35 (9) among all integer competitors.
This uses total natural logarithmic measure with the leading coefficient and multiplicities throughout.
The argument applies separately to any admissible rule selected after the input is known.
It provides no general existence of a positive integral competitor or uniform Mahler measure gap.

### Source evidence and scope

I found the source identifications adequate for the uses in v350.
I accepted the recorded statements and checked their applicability without a fresh inspection of the original publications or an independent audit of their proofs.
Den09 arXiv v1, §1, pages 1–2 supplies the probability integral.
The root sum follows from the centered formula (1.2) in Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4 after removal of zero roots, with integrable boundary logarithms.
After this removal the polynomial is analytic past the closed disk and nonzero at the center.
The two nonnegative Borel functions on finite measure spaces meet Tao11, preliminary edition, Theorem 1.7.15, pages 200–201.
The repeated integral display in Theorem 1.7.21 plays no role.
The polynomial factorizations and compact disk maximum use Sha23, May 2023, Theorem 6.33 and Corollaries 6.34 and 7.52, pages 54 and 88, with constant polynomials handled directly.
Mas12, page 2, Problem 7(a) identifies Newton's identities for the first four orders, which the candidate derives by logarithmic differentiation.
I checked the cited Chebyshev normalization and the local alternation proof separately from the earlier Laurent sampling comparison.
The earlier linear denominator restrictions and the simple boundary zero in v349 supply context for the extensions proved here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v350 context](../../claims/Yin_C_G0904_v350.md#origin) | I checked the comparison with the two earlier denominator ranges. |
| [Finding](#finding) | [C904 v350 statement](../../claims/Yin_C_G0904_v350.md#statement) | I checked the uniform quantifiers, both degree ranges, coefficient conditions, signs and consequences for monic factors. |
| [Finding](#finding) | [Largest index](../../claims/Yin_C_G0904_v350.md#index) | I checked diagonal uniqueness, both integration orders, the exceptional slices and the integer leading coefficient bound. |
| [Finding](#finding) | [Degree ratio](../../claims/Yin_C_G0904_v350.md#ratio) | I checked every power sum order, both integrality cases for the index, the pole test and the squarefree coefficient in (7). |
| [Finding](#finding) | [Integer translation](../../claims/Yin_C_G0904_v350.md#shift) | I checked counting, the uniform contradiction for the first moment and coefficient elimination through the growing cutoff. |
| [Finding](#finding) | [Exceptional parameters](../../claims/Yin_C_G0904_v350.md#parameters) | I checked the quartic truncation, quadratic logarithm, uniform factorial tail and return to the strict denominator bound. |
| [Finding](#finding) | [Boundary multiplicity](../../claims/Yin_C_G0904_v350.md#boundary) | I checked the complex disk argument, radial orders, simultaneous division and reversal in the prescribed degree. |
| [Finding](#finding) | [Reciprocal rules](../../claims/Yin_C_G0904_v350.md#reciprocal) | I checked the two degrees, sign removal, quadratic quotient and the shifted second coefficient in (13). |
| [Finding](#finding) | [Derivative coefficient](../../claims/Yin_C_G0904_v350.md#weight) | I checked diagonal reconstruction, translation for every real parameter, pole signs, the contradiction and the converse. |
| [Finding](#finding) | [General rules](../../claims/Yin_C_G0904_v350.md#general) | I checked both reversals, the mixed mean case, both orders of opposite signs and both parities. |
| [Finding](#finding) | [Mean pencils](../../claims/Yin_C_G0904_v350.md#mean) | I checked necessity and sufficiency, constant rules, the unit leading coefficient and the example above the old threshold. |
| [Finding](#finding) | [Equality example](../../claims/Yin_C_G0904_v350.md#sharp) | I checked the least denominator, derivative multiplicities and the example with positive output measure. |
| [Finding](#finding) | [Record comparison](../../claims/Yin_C_G0904_v350.md#records) | I checked the trace bound, both derivative signs, monic rational quotients and comparison through degree $2g-1$. |
| [Finding](#finding) | [C904 v348 statement](../../claims/Yin_C_G0904_v348.md#statement) | I checked the affine coordinates and the original linear denominator and degree restrictions. |
| [Finding](#finding) | [C904 v348 power sums](../../claims/Yin_C_G0904_v348.md#power) | I checked the formal logarithm, the diagonal leading coefficient bound and the independent signs. |
| [Finding](#finding) | [C904 v348 ratio](../../claims/Yin_C_G0904_v348.md#slope) | I identified the earlier use of a linear denominator bound when excluding size two. |
| [Finding](#finding) | [C904 v348 diagonal](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked the geometric series argument with repeated and zero parameters. |
| [Finding](#finding) | [C904 v348 shift](../../claims/Yin_C_G0904_v348.md#centering) | I checked the counting identity and which estimates require new bounds at quadratic scale. |
| [Finding](#finding) | [C904 v348 final coefficients](../../claims/Yin_C_G0904_v348.md#last) | I checked the ordered disjoint supports in (10) and the translation of the exponential generating function. |
| [Finding](#finding) | [C904 v348 examples](../../claims/Yin_C_G0904_v348.md#controls) | I checked the normalized derivative, its two signs and the denominator on the cube. |
| [Finding](#finding) | [C904 v349 statement](../../claims/Yin_C_G0904_v349.md#statement) | I checked the comparison with the unit coefficient pencil at the earlier threshold. |
| [Finding](#finding) | [C904 v349 symmetrization](../../claims/Yin_C_G0904_v349.md#symmetric) | I checked the two auxiliary polynomials and the exterior modulus estimate. |
| [Finding](#finding) | [C904 v349 divisor](../../claims/Yin_C_G0904_v349.md#factor) | I checked the complex trace substitution and the scope of the earlier simple boundary factor. |
| [Finding](#finding) | [C904 v349 measures](../../claims/Yin_C_G0904_v349.md#measure) | I checked the root excess inequality and the comparison of monic factors at a strict record. |
| [Finding](#finding) | [C1010 v7 circle estimate](../../claims/Yin_C_G1010_v7.md#circle) | I checked the successive leading coefficient argument used for comparison in (5). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the bounded degree minima and the strict record definition in (9). |
| [Finding](#finding) | [C904 v28 statement](../../claims/Yin_C_G0904_v28.md#statement) | I checked the order one specialization and the conversion from multiplicative measure. |
| [Finding](#finding) | [C904 v28 contraction](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the scaled polynomial, submean inequality, strict interior bound and normalization. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, normalized Haar measure and the convention at zeros. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading coefficient, multiplicities and monomial removal. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the treatment of zeros on the circle. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the two nonnegative logarithmic parts on a product of circles. |
| [Finding](#finding) | [Sha23 polynomial results](../literature/Sha23/readme.md#polynomials) | I checked the recorded statements for complex factorization and maxima on closed disks. |
| [Finding](#finding) | [Mas12 attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | I checked the sign convention and the four applicable orders of the recurrence. |
| [Finding](#finding) | [C1010 v2 coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace polynomial and its reciprocal lift. |
| [Finding](#finding) | [C1010 v2 Chebyshev polynomials](../../claims/Yin_C_G1010_v2.md#powers) | I checked monicity and the scaling on the interval of length four. |
| [Finding](#finding) | [C43 v2 cosine attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded DLMF 18.5.1 identification behind the recurrence. |
| [Finding](#finding) | [C934 v9 sampling](../../claims/Yin_C_G0934_v9.md#classification) | I checked the alternating Laurent average as a comparison. |
| [Finding](#finding) | [C934 v9 attribution](../../claims/Yin_C_G0934_v9.md#origin) | I checked the reference to the monic extremal property in DLMF §18.38(i). |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the prior coverage of degree loss, the zero coordinate and strict contraction. |
| [Finding](#finding) | [R3242 v1](Yin_R_G3242_v1.md#finding) | I checked the earlier coverage of the leading coefficient test and its attribution. |
| [Finding](#finding) | [R3243 v1](Yin_R_G3243_v1.md#finding) | I checked the earlier coverage of alternation, bounded powers and the derivative interface. |
| [Finding](#finding) | [R3246 v1](Yin_R_G3246_v1.md#finding) | I checked the earlier coverage of complex traces and boundary vanishing. |
| [Finding](#finding) | [R3247 v1](Yin_R_G3247_v1.md#finding) | I checked the earlier scope of diagonal division, degree loss and reflection. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of attainment and strict minima among integer polynomials. |
| [Finding](#finding) | [R3045 v1](Yin_R_G3045_v1.md#finding) | I checked the prior scope of the one-variable leading coefficient estimate. |
| [Finding](#finding) | [R3046 v1](Yin_R_G3046_v1.md#finding) | I checked the prior integrability argument for the successive circle means. |
