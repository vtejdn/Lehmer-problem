---
author: Yin
---

# Independent review of the content and height bounds for two twisted powers

## Finding

I found no mathematical gap in (1), (2) or the final positive saving of [C944 v22](../../claims/Yin_C_G0944_v22.md#statement) under their stated hypotheses.
The discriminant term uses the prescribed field $K$ and only the primes dividing $C_P$.
The saving requires the small total measure of the original $\alpha$ and the specified choice of $L$.

I completed this initial independent review for Sheng Yin at 2026-12-27T21:55 UTC as an isolated AI reviewer in a fresh context with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G0944_v22.md` with SHA-256 `8A7891455638DF6682007CE6B4F9F92FAF129429FF0BBE34151EE850184614BA`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the fixed input decisions, relevant earlier findings and local source evidence with the uses below.
I received no proof development dialogue or author defense.

### Multiplicity and size

Affine rank two and rational irreducibility imply positive partial degrees and exclude either variable as a factor.
The coefficients in $Y$ have no common nonconstant factor in $\mathbb Q[X]$, so the function field has degree $n$ over $\mathbb Q(X)$.
All generic roots are simple and nonzero.
The subfield $\mathbb Q(X,\kappa)$ has degree $r$ over $\mathbb Q(X)$, and each embedding over this base extends in exactly $n/r$ ways by separability.
Thus $G/A$ is the product of the monic linear factors for the distinct slope images, and evaluation at $q/j$ followed by multiplication by $j^r$ gives
$$
 \prod_{i=1}^n(q-j\kappa_i)=(P/A)^{n/r}.
$$
Extending the base to a Gauss field preserves this identity with all $n$ roots counted.
This accounts for degree loss even when the curve splits over the constants.

The formal Sylvester determinant has $2n$ columns of $X$-degree at most $b$ and $n$ columns linear in $W$.
Its coefficient of $W^n$ is nonzero by the root product for $YF_Y$.
Primitivity gives divisibility by $G$ over $\mathbb Q[X,W]$ and then an integral cofactor by clearing scalar denominators and reducing modulo each possible denominator prime.
Both factors have bounded partial degrees by additivity.
On their two coefficient unit spheres the continuous maximum coefficient modulus of the product has a positive minimum because no product vanishes.
The integral cofactor has norm at least one, so the determinant bound gives $\log\|G\|_\infty=O_b(1+\log\|F\|_\infty)$.

An identically vanishing factor $q-j\kappa_i$ would imply polynomial divisibility of $jXF_X+qYF_Y$ by $F$.
The partial degrees force proportionality, so all support weights $ju+qv$ would be equal, impossible by affine rank two.
On the tail $q>b$ even gives pairwise distinct weights by coprimality.
Thus $P\ne0$, and $\|P\|_\infty\le(r+1)q^r\|G\|_\infty$ proves the claimed size bound for both contents.
The node of v14 illustrates the reason for using the minimal equation, since at $X=1$ the resultant loses a factor $(X-1)^2$ on passing to the slope equation and $A(1)=8$.

### Local comparison and the two averages

For the Gauss valuation the difference of the two content exponents is $(r/n)\sum_i v_p(q-j\kappa_i)$.
Outside $\mathcal P$ it is $-v_p(C_A)\le0$.
At each remaining prime v16 permits any maximizing pair for all roots at once.
In its proof the distinct weights allow elimination of all terms except one of least valuation by the product of the other linear factors in the weight variable.
Writing $s=v_p(q-j\kappa)$, $h$ for the number of terms and $u$ for the error parameter of v16, the range $s>8hu$ forces a weight difference of valuation greater than $6u$ by (4) there.
Coprimality and the derivative estimate give $v_p(j)\le u$ in this range, excluding a difference in the first exponent alone.
Division by the gcd of the two exponent differences costs at most $u$, so $t_p>5u$ for every maximizer.
The width argument excludes a constant character, and the roots of the bounded resultant coefficients together with zero give a Galois-stable list of bounded size and splitting degree.
Their heights are $O_b(1+\log\|F\|_\infty)$ by the one-variable root formula and integral factorization.

In the notation of v16, rescaling $Z=X^m\eta^l$ at a nearest center $c$ to depth $a=v_p(Z-c)$ makes the reduction of $(Z-c)/\rho$ transcendental for $v_p(\rho)=a$.
Indeed each linear factor attains its Gauss norm there by maximality, so algebraic reduction would force the reduction of $X$ to be algebraic in the normalized resultant equation.
The two derivative bounds of v15 thus apply at the same valuation with degrees at most $b$ and $2b^3$.
Both derivative losses are at most $u$.
In the large range the identity $j\delta Z/Z=mj+lq-l(q-j\kappa)$ yields $a-v_p(Z)\ge\min(t_p,s)-2u>3u$.
If $s>t_p+u$, the two error terms in $\delta Z-((mj+lq)/j)c$ have valuations exceeding the constant's valuation by $a-v_p(Z)$ and $v_p(l)+s-t_p$, both larger than $u$, contradicting the trace bound since the local degree over the completed $X$ field is at most $b$.
Hence $s\le t_p+u$ and $s\le a-v_p(Z)+3u$ in that range.
Clipping $a$ at zero and $t_p$ now gives (1) of v16 with the extra $l|v_p(\eta)|$ covering either sign of $v_p(Z)$.
The fixed error in v16 covers $s\le8hu$ directly.

The actual coordinates are units with $h(x)=jh(\beta)=o(L)$ and $h(y)=qh(\beta)=O(L)$.
The growing degree of $x$ and rational irreducibility therefore suffice for v20.
Gauss multiplicativity applied to $F$ and its reversal identifies the sums of negative and positive parts of the root valuations with $v_p(\operatorname{cont}F_n)$ and $v_p(\operatorname{cont}F_0)$ respectively.
The sum of the logarithms of these contents is $o(L)$ by the transfer for $Y,Y^{-1}$, since each absolute valuation is at most the clipping depth given by their sum and both actual tests have depth zero.
Thus the total root error is $o(L)$, and the fixed integer error costs at most $C_b\log M_b$.
This gives (5) with the multiplier $r/n$ intact.

All $mj+lq$ lie between $q-bj$ and $b(q+j)$, so they are positive on a common tail.
The primes assigned to each pair contribute at most $\log(mj+lq)$ in total depth weighted by $\log p$.
Summing over the fixed list gives $O_b(\log q)$, and $n_p h(\beta)=O(L)$ uniformly.
Depth zero gives zero on both sides of the transfer, even at an exact hit.
For each nonempty positive-depth part the integer $\prod p^{t_p}$ and the Laurent list $X^mY^l-c$ meet all bounds of v20, including for negative $m$.
A common finite extension of the local constants can contain the centers in both Gauss calculations.

Write $K_0=\mathbb Q(x,y)$ and let $E$ be the Galois field of the chosen list.
In v20 an orbit of size $s_O$ on the generic roots and coefficient actions contributes $s_O/n$ actions at a root of a factor through the point.
Primitivity after clearing Laurent denominators gives the corresponding equation at the point, and the multiplication matrix counts the generic images with their multiplicities.
Hence the two weights agree at $s_O/(n[E:\mathbb Q])$.
Each embedding of $K_0$ has $[EK_0:K_0]$ lifts, and composition with all coefficient actions exhausts the coefficient embeddings for each lift, even with nontrivial intersection.
The full maximum is invariant under that action.
The two sign selections for the unscaled means and the bounded sublist argument in v20 give a weighted sum of absolute discrepancies of size $o(L)$.
In particular the error is incurred only a bounded number of times across the parts.
Passing from $K_0$ to $K$ repeats every embedding $[K:K_0]$ times and leaves its normalized average unchanged.

### The prescribed primes and twists

With the centers fixed at $p$, the test value before subtraction is $\sigma(\zeta^m\xi^l\beta^{n_p})$.
Apply C901 v627 on the union of positive-depth parts with $m_p=t_p$, so $p^{m_p}\mid n_p$.
The common bound on the number of centers is independent of the phases.
The phase is in $K$, and the product of the $p$-parts of its varying orders divides $T$, giving $H_0\le\log T=o(L)$.
Take $D$ to be the minimum degree of a positive power of $\beta$.
Using a common multiple of the orders of the torsion quotients omits at most $d^2/D$ ordered pairs, also when the same image of $\beta$ occurs repeatedly.

For phase order of valuation $a_p$, raising to $p^{a_p}$ leaves a phase of order prime to $p$ whose $p^{m_p+a_p}$-th root exists in its cyclic group.
This keeps the smaller powers inside $K$.
The first $a_p$ levels cost at most $a_p$ per pair and the remaining levels have heights $(n_p/p^s)h(\beta)$ for $1\le s\le m_p$.
Up to $Y=L/\sqrt{\log L}$ the prime powers cost $O(Y)$ by the dyadic binomial bound.
Beyond it the binomial valuation inequality telescopes to at most twice the first remaining valuation per pair.
The product of the corresponding quotient differences over all nontorsion pairs is a nonzero rational integer by Galois invariance and integrality of units and their inverses.
The complex product bound after normalization costs at most $\log 2+2n_p h(\beta)/p^s$ at this first remaining level.
There are $O(L/\log L)$ primes by the factorial bound, giving total cost $H_0+O(L/\sqrt{\log L})$.

For a common center the quotient of the two tested units differs from one to at least the lesser clipped depth by subtraction and division by a unit.
Raising to $p^{a_p}$ preserves this inequality, so v626 (4) applies at level $m_p+a_p$ in the compositum of the two actual local fields.
Its real-depth loss $6/(p-1)$ and the compositum loss $2/(p-1)$ leave one further term $1/\max(e_i,e_j)$ after subtracting the larger original different.
Equal residues by injectivity of Frobenius and a common lift in the unramified subfield bound the last truncated term below by this amount.
Thus the intersection length is at most twice the truncated sum plus $8/(p-1)$.
The weighted domain of integration over centers and depths has measure $O(L)$.
The integral of the squared counts divided by $d^2$ is $o(L)$ by the intersection bound, since omitted pairs cost $O(L/D)$ and $\log p/(p-1)\le1$.
Cauchy–Schwarz therefore bounds the mean total excess above the differents by $o(L)$.
At a place of ramification index $e$, residue degree $f$ and different exponent $a$, the $ef$ embeddings contribute $ef(a/e)=fa$ in total.
This recovers the discriminant of $K$ after summing and the stated normalization after dividing by $d$.
Restoring the zero-depth primes can only increase the discriminant bound, including when the positive-depth set is empty.
The generic mean already divides by $n$, so (5) now gives exactly $r\delta_{\mathcal P}(K)+o(L)$ in (1).

### The complex disk and the full coefficient norm

The nonzero $F_i$, $A$ and the formal resultant with $YF_Y$ have total degree at most $b(b+1)+4b^2$.
A fixed collection of more disjoint closed disks than this bound inside the unit disk supplies a root-free disk of radius bounded below in terms of $b$.
On the concentric half-radius disk each root $a$ of a listed polynomial has $|X-a|\ge\rho/2$.
Multiplying $1+|a|\le(1+4/\rho)|X-a|$ over these roots bounds the full coefficient maximum by a fixed multiple of the modulus of the polynomial there.
Constants satisfy the same comparison.
The leading and constant rows and the resultant stay nonzero, giving $n$ simple, finite, nonzero branches.
For polynomial dependence on $X$ the geometric expansion on each root contour is locally uniform by compactness and the nonvanishing denominator there.
The contour count stays one, the first moment is holomorphic, and distinctness keeps the labels along radial segments locally consistent.

The two largest terms in the equation differ in modulus by a factor at most $n$.
Consequently the possible log moduli on any one branch lie in a union of at most $\binom{n+1}{2}$ intervals of length $O_b(1)$.
Connectedness bounds the diameter by the sum of those lengths even when the maximizing indices change.
Cauchy's estimate at radius $\rho/2$ now gives $|cY_i'(c)/Y_i(c)|=O_b(1)$.
Implicit differentiation identifies this quantity in modulus with the slope, so all $|q-j\kappa_i(c)|\ge q/2$ eventually.
The product in (3) is symmetric in the roots and specializes with all denominators nonzero on this disk.
Taking the $r/n$ power of its modulus yields $|P(c)|\ge |A(c)|(q/2)^r$.
Using $\deg_XP\le2b^2$ and the lower comparison for $A$ gives (6) for the full norms.

### Specialization and integer content

The homogeneous change of variables has matrix with rows $(qB,-J)$ and $(jB,0)$ and determinant $jBJ$.
The homogenization of $G$ is irreducible over $\mathbb Q(X)$ since its top coefficient excludes a factor of the homogenizing variable.
After the change, $B^rP$ is nonzero, so dehomogenization retains degree $r$ and irreducibility.
Invertibility on the coefficient vector over $\mathbb Q$ preserves the absence of a common nonconstant factor in $X$.
This proves rational irreducibility of $H$, including when $r=1$.

The numerator of the generic identity after clearing $(YF_Y)^r$ is divisible by $F$ over $\mathbb Q[X,Y]$ by primitivity.
At $(x,y)$ the slope denominator is nonzero, and for $v=J/(Bz)$ the nonzero denominator $jBv$ gives $(qBv-J)/(jBv)=(q-z)/j=-xF_X/(yF_Y)$.
Thus $H(x,v)=0$.
The derivative evaluations have height at most $b(h(x)+h(y))+\log\|F\|_\infty+O_b(1)$ by integrality at finite places and the coefficient sums at infinity.
The product, quotient and sum bounds then give $h(v)=O(L)$ with the stated scale restrictions, including $F_X(x,y)=0$.

Only (1) of v9 is needed, with rational irreducibility, bounded degrees, growing degree of $x$ and $h(x)=o(L)$.
For fixed boxes elimination excludes extra relations by the degree of $x$.
In the upper estimate of v8 the complementary minors and the volume of the shifts give limiting coefficient $r$ on $h(v)$ by sending the base box size to infinity first.
For the reverse estimate the two end strips in v9 have degrees below $r$, so simultaneous vanishing would force both to be zero by the same elimination.
The product formula saves $N-2r+1$ powers for strip box height $N$, and the multiplier of $h_{\rm pr}(H)$ after the base limit is $(N-r)/(N-2r+1)$, tending to one.
These limits are taken after the sequence limit at fixed box sizes.
This verifies $h_{\rm pr}(H)=r h(v)+o(L)$ for the varying scales.

At $p\nmid B$ the top row $B^rP$ bounds the content exponent by $v_p(C_P)$.
At $p\mid B$, coprimality and $C_A\mid J$ give $p\nmid JC_A$, so the constant row $(-J)^r A$ has a unit coefficient.
Consequently
$$
 r(h(v)-\log B)\ge \log\|P\|_\infty-\log C_P-o(L)
 \ge r\log q+h_{\rm pr}(A)-r\delta_{\mathcal P}(K)-o(L).
$$
Division by $r\ge1$ proves (2).
The stronger prescription $C_A C_P\mid J$ is feasible by the content bounds, for instance with $J=C_A C_P$ and $B=1$.

### The leading coefficient for a twisted power

In v19 the normalized absolute component through the point has $t$ distinct conjugates whose product equals $F$ up to a rational scalar by rational irreducibility.
If its $Y$-degree is $s$, then $ts=n$.
Setting a coefficient of the top row to one by $Y\mapsto\lambda Y$ costs degree at most $s$ over its degree-$t$ coefficient field.
Denote this new coefficient field by $E$ in the rest of this section.
Its degree is at most $n$, independently of $K$ and the twists.
The homogeneous derivative identity descends to the component because the other factors are coprime to it, and both Euler derivatives commute with this scaling.

I checked the uniform estimate in v19 before applying its evaluation bound.
For a derivation fixing the monic normalization of $A$, the correction to the logarithmic variation at $X=a+T^e$ is $-(\delta a)\kappa/X$.
It vanishes at zero and the roots of $A$ by separability over the constants, and elsewhere the slope equation divided by its unit leading coefficient ensures regularity.
At infinity coefficient differentiation fixes $T^{-e}$.
The characteristic coefficients have no poles, forcing constant logarithmic variation, which the two prescribed coefficients in distinct rows eliminate.
In the field of stabilized sequences the polynomial identity and absolute irreducibility persist, since a factorization would specialize on a common tail.
The algebraic relations obtained by the derivation argument therefore specialize with a surviving nonzero coefficient.
Clearing powers of the leading coefficient of the primitive part of $A$ bounds the rescaled component height by $O_b(1+h_{\rm pr}(A))$.
Evaluation uses only incidence, since an identically zero specialization would give a vertical factor.
This gives $h(y/\lambda)\ll_b1+h(x)+h_{\rm pr}(A)$ even if the specialized degree drops.

Put $a=[E(\alpha):E]$.
The norm $\omega$ of $\alpha$ to $E$ has height at most $a h(\alpha)\le m(P_\alpha)\to0$.
Bounded-degree finiteness forces $\omega$ to be torsion on the tail before raising it to $gq$.
Taking the norm of $\alpha^{gq}/\lambda$ counts all $a$ embeddings with multiplicity and gives $\omega^{gq}\lambda^{-a}$.
Thus $h(\lambda)\le h(\alpha^{gq}/\lambda)=h(y/\lambda)$, with the last equality using torsion invariance at every place.
The twist $\xi$ need never enter the norm field.
Undoing the scaling and multiplying all conjugate components costs at most $n h(\lambda)$ in addition to $t$ times the rescaled component height and $O_b(1)$.
Hence $L=h_{\rm pr}(F)\le C_b(1+h(x)+h_{\rm pr}(A))$ for some $C_b>0$.
Eventually $h_{\rm pr}(A)\ge L/(2C_b)$, so $r\le b$ allows the saving $c_b=1/(4bC_b)$ after absorbing the error in (2).

### Evidence and limits

I found the local source evidence sufficient at the uses below.
I used the recorded inspections without independently re-auditing the original publications.
Smy08 supplies $m(P_\alpha)=[\mathbb Q(\alpha):\mathbb Q]h(\alpha)$ including the leading coefficient.
Its separate resultant objection and the height wording flagged in Den09 do not enter these deductions.
I used Den09 for the root formula and logarithmic integrability, and the centered Jensen formula in Hay59 allows boundary zeros after reversing a slice of actual degree.
The formal resultant exponent follows from the Sylvester block computation in v11.
For unramified base change I used the recorded Stacks Project statement for each field factor, and for the discriminant I used Conrad's Theorem 4.8 and the local trace pairings.
Neither use depends on the unverified Serre attribution in ND26 U002.

The seven directly cited Claim bodies through their last text line with one final LF reproduce the candidate digests in [R2380](Yin_R_G2380_v1.md#finding), [R2384](Yin_R_G2384_v1.md#finding), [R2388](Yin_R_G2388_v1.md#finding), [R2392](Yin_R_G2392_v1.md#finding), [R2396](Yin_R_G2396_v1.md#finding), [R2397](Yin_R_G2397_v1.md#finding) and [R2398](Yin_R_G2398_v1.md#finding) respectively for C944 v9, v11, v14, v16, v19, v20 and C901 v627.
I checked the relevant arguments independently and compared those findings at their recorded scopes.
The corresponding digest of C345 v965 differs from the one in [R2186](Yin_R_G2186_v1.md#finding).
I checked its current local degree and different formulas directly.
Interpolation on the integral power basis gives the trace dual by division by the minimal polynomial derivative, and trace transitivity tested on all integral base multiples gives the tower product.
Dividing its logarithmic valuations by $\log p$ gives exactly the normalization used in v626.

The estimates require bounded partial degrees and give no complementary upper bound at the prescribed primes.
This review covers only the intermediate Claim and gives no Task verdict on the unrestricted gap in total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0944_v22.md#origin) | I checked the distinction between the minimal equation and the resultant at a singular fibre. |
| [Finding](#finding) | [Two scales](../../claims/Yin_C_G0944_v22.md#statement) | I checked all sequence assumptions, both inequalities, the prescription for J and the extra hypotheses for the saving. |
| [Finding](#finding) | [Generic images](../../claims/Yin_C_G0944_v22.md#images) | I checked both degree bounds, the integral cofactor estimate, nonvanishing and the multiplicity in (3). |
| [Finding](#finding) | [Local contents](../../claims/Yin_C_G0944_v22.md#local) | I checked the restriction to the primes of the numerator content, the character choice, (4) and the errors in (5). |
| [Finding](#finding) | [Comparison of averages](../../claims/Yin_C_G0944_v22.md#transfer) | I checked the stable lists, field extensions, phase cost and the factor multiplying the discriminant in (1). |
| [Finding](#finding) | [Full coefficient size](../../claims/Yin_C_G0944_v22.md#complex) | I checked the common disk, continuation, derivative bound and specialization of the product giving (6). |
| [Finding](#finding) | [Scaled inverse](../../claims/Yin_C_G0944_v22.md#scaled) | I checked irreducibility, evaluation, the two rows in (7) and the projective height calculation proving (2). |
| [Finding](#finding) | [Twisted second coordinate](../../claims/Yin_C_G0944_v22.md#power) | I checked the component bound, the field of the relative norm and the eventual saving. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v22.md#limits) | I checked which primes, fields and degree restrictions remain in the comparison. |
| [Finding](#finding) | [C944 v14 example](../../claims/Yin_C_G0944_v14.md#node) | I checked the cancellation at the node as motivation only. |
| [Finding](#finding) | [C944 v14 elimination](../../claims/Yin_C_G0944_v14.md#equation) | I checked that the determinant and clearing of denominators use rational irreducibility. |
| [Finding](#finding) | [C944 v19 slope equation](../../claims/Yin_C_G0944_v19.md#statement) | I checked the primitive normalization of G and the untwisted scope of the height result. |
| [Finding](#finding) | [C944 v19 component identity](../../claims/Yin_C_G0944_v19.md#slope) | I checked the formal degrees, divisibility and passage through a scaled absolute component. |
| [Finding](#finding) | [C944 v16 local bound](../../claims/Yin_C_G0944_v16.md#statement) | I checked (1) with a single maximizing pair for all roots and both signs of their valuations. |
| [Finding](#finding) | [C944 v16 centers](../../claims/Yin_C_G0944_v16.md#characters) | I checked the field degree, Galois stability, cardinality and height bounds. |
| [Finding](#finding) | [C944 v20 transfer](../../claims/Yin_C_G0944_v20.md#statement) | I checked (1) for the Gauss maximum and (2) and (3) for both endpoint contents. |
| [Finding](#finding) | [C901 v627 twists](../../claims/Yin_C_G0901_v627.md#statement) | I checked both bounds in (1) on the positive-depth union with the prescribed field and common centers. |
| [Finding](#finding) | [C944 v11 disk](../../claims/Yin_C_G0944_v11.md#disk) | I checked the coefficient estimates for the enlarged collection of bounded-degree polynomials. |
| [Finding](#finding) | [C944 v11 analytic branches](../../claims/Yin_C_G0944_v11.md#branches) | I checked continuation with general polynomial dependence on the parameter. |
| [Finding](#finding) | [C944 v11 log moduli](../../claims/Yin_C_G0944_v11.md#moduli) | I checked the interval lengths, connectedness and derivative estimate. |
| [Finding](#finding) | [C944 v9 heights](../../claims/Yin_C_G0944_v9.md#statement) | I checked (1) for the transformed rational equation and for the orbit equations of v20. |
| [Finding](#finding) | [C944 v19 normalization](../../claims/Yin_C_G0944_v19.md#component) | I checked the two chosen coefficients and the degree bound for the field containing the scale. |
| [Finding](#finding) | [C944 v19 evaluation](../../claims/Yin_C_G0944_v19.md#evaluation) | I checked (10) at the twisted incidence point with the actual specialized degree. |
| [Finding](#finding) | [C944 v19 relative norm](../../claims/Yin_C_G0944_v19.md#norm) | I checked the norm of the original number and then of its untwisted scaled power. |
| [Finding](#finding) | [C944 v19 conjugate product](../../claims/Yin_C_G0944_v19.md#product) | I checked the coefficient cost of undoing the scale and the rational scalar cancellation. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree divisor, the leading term and bounded-degree finiteness in the recorded v2 normalization. |
| [Finding](#finding) | [C944 v11 product](../../claims/Yin_C_G0944_v11.md#values) | I checked the leading coefficient power in the padded Sylvester determinant. |
| [Finding](#finding) | [C944 v15 derivations](../../claims/Yin_C_G0944_v15.md#statement) | I checked the two derivative bounds and trace obstruction for the completed fields in v16. |
| [Finding](#finding) | [C944 v16 clipping](../../claims/Yin_C_G0944_v16.md#trace) | I checked the strict contradiction that retains coefficient one. |
| [Finding](#finding) | [C944 v20 embeddings](../../claims/Yin_C_G0944_v20.md#lifts) | I checked that each point embedding receives equal weight when the fields intersect. |
| [Finding](#finding) | [C944 v20 endpoints](../../claims/Yin_C_G0944_v20.md#ends) | I checked the lossless clipping of absolute root valuations with the product of endpoint contents. |
| [Finding](#finding) | [C901 v627 norm](../../claims/Yin_C_G0901_v627.md#norm) | I checked the truncated levels and the nonzero integer product before selecting pairs by centers. |
| [Finding](#finding) | [C901 v627 intersections](../../claims/Yin_C_G0901_v627.md#intersection) | I checked the use of the compositum and the absorption of the ramification term. |
| [Finding](#finding) | [C901 v627 sum](../../claims/Yin_C_G0901_v627.md#average) | I checked the interval integral and the embedding count for the prescribed discriminant. |
| [Finding](#finding) | [C901 v626 real depth](../../claims/Yin_C_G0901_v626.md#fraction) | I checked (4) at the enlarged level for the quotient of two units. |
| [Finding](#finding) | [C901 v626 local fields](../../claims/Yin_C_G0901_v626.md#fields) | I checked (5) with the original normalized differents of the two fields. |
| [Finding](#finding) | [C345 v965 local degree](../../claims/Yin_C_G0345_v965.md#local) | I checked the present lattice calculation of local degree. |
| [Finding](#finding) | [C345 v965 duality](../../claims/Yin_C_G0345_v965.md#dual) | I checked the present formulas (2) and (3) and their valuation normalization. |
| [Finding](#finding) | [C944 v9 reverse inequality](../../claims/Yin_C_G0944_v9.md#strips) | I checked the strip dimensions, nonvanishing and order of limits. |
| [Finding](#finding) | [C944 v8 elimination](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the bounded eliminant and the limiting coefficient for a single base variable. |
| [Finding](#finding) | [C944 v8 shifts](../../claims/Yin_C_G0944_v8.md#volume) | I checked the Gauss and archimedean lower bounds on the minors. |
| [Finding](#finding) | [C944 v19 variation](../../claims/Yin_C_G0944_v19.md#input) | I checked regularity at moving centers and infinity without reciprocity. |
| [Finding](#finding) | [C944 v19 coefficients](../../claims/Yin_C_G0944_v19.md#fixed) | I checked that the two normalizations eliminate the constant variation. |
| [Finding](#finding) | [C944 v19 uniformity](../../claims/Yin_C_G0944_v19.md#sequence) | I checked that the sequence field preserves the slope identity and irreducibility. |
| [Finding](#finding) | [C944 v19 specialization](../../claims/Yin_C_G0944_v19.md#transfer) | I checked the height estimate after clearing the primitive leading coefficient. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable root product and integrability of the log modulus of nonzero Laurent polynomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary-zero convention for the centered Jensen formula used in v8. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the actual-degree resultant convention underlying the block calculation in v11. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the splitting field and orbit facts for the component count. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content identity in Lemma III.6.11 for clearing denominators over a unique factorization domain. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion of prime-ideal valuations and the local degree weights. |
| [Finding](#finding) | [ND26 U002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded lifting statements and the unramified field factor under base change. |
| [Finding](#finding) | [ND26 U002 trace dual](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the normalization and the limit of the Serre attribution. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the discriminant exponent via the norm of the different in Theorem 4.8. |
