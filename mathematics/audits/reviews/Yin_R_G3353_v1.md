---
author: Yin
---

# Rational scalars in the leading coefficient at a single unit

## Finding

I found no mathematical gap in (2), (3) or the sparse estimate (4) of [C1028 v22](../../claims/Yin_C_G1028_v22.md#statement) at the source scope below.
The argument covers either sign of the rational scalar, including comparable numerator and denominator, every integer order and unrestricted degrees of the coefficient field and the nonzero algebraic multiplier.
It requires only the prescribed point and no condition on degrees of powers.
It gives no existence result for a quotient of small joint height and makes no Task decision.

I completed this intermediate review for Sheng Yin at 2027-01-01T15:39 UTC as a delegated Codex reviewer in a fresh isolated context.
I took no part in developing or repairing the proof.
I checked the entire 28,661-byte working file `mathematics/claims/Yin_C_G1028_v22.md` at SHA-256 `5DF3F29EA39B3A6FF47071EBE3D58CD4E73ABC07CE6F9D4DD6F5502B53A79D97`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories and selectors withheld.
I then compared the selected decisions, fixed reviews and local source evidence at the interfaces used here.
I received no proof-development dialogue or author defense.

### Heights and the labelled relation

Removing the zeros at zero by a monomial shift permits centered Jensen at radius one.
Each interior correction cancels the corresponding log radius in the constant term, and circle zeros give integrable logarithms and zero correction.
The total thus includes the log modulus of the leading coefficient and all multiplicities.
For the pair, the log maximum is bounded above and dominates the integrable log modulus of either entry.
Using the leading coefficient of that entry at every place gives $H\ge0$ by the product formula.

At a prime above $p$ of ramification index $e$ and residue degree $f$, the logarithm $-f\operatorname{ord}_{\mathfrak p}(z)\log p$ already includes the local degree $ef$ for the absolute value extending $|p|_p=p^{-1}$.
Relative local degrees sum to the extension degree, and every complex embedding extends with this same multiplicity.
Counting both members of each complex pair therefore preserves the normalized heights under extension.
For the unit, the means of $\max(0,t_\sigma)$ and $\max(0,-t_\sigma)$ both equal $h_0=\mu/d$.
The coefficient bound $2^j\exp(1)$ for monic polynomials of degree $j\le10$ and logarithmic measure at most one gives a finite list, with $X-2$ a positive example.
The strict cutoff exists and forces $d>10$.

Inverting $c$ and swapping the rows preserves $Y$.
If every minimal part were confined to one label, summing the parts of label $A$ would give $A(\alpha)=0$.
In a mixed minimal part each single-row subsum is proper, so every nonempty one survives evaluation and transport.
Deleting entries lowers or preserves each local maximum before rescaling, and rescaling costs zero globally.
After normalization one coefficient is one, so the costs in (6) are nonnegative.

The shifted evaluation pair represents $[1:c]$ and costs at most $J+Wh_0$.
At a gap from $a'$ to $a'+b$ the nonzero prefix has archimedean log modulus at most
$$
 J_\tau+\log^+|c|+a't_\tau+b\min(0,t_\tau).
$$
For negative $t_\tau$ this follows from the complementary sum.
At finite primes the bound is $J_{\mathfrak p}+\log^+|c|_{\mathfrak p}$.
The scalar terms total $Y$ after normalization, including the full denominator cost when $|c|\le1$.
Thus $bh_0\le J+Y$ by the product formula, proving (6) even with coincident positions in the two rows.

### A single scale and the uniform row bound

An unbounded ratio in (4) at fixed $\epsilon$ implies (5), also if $d$ stays bounded.
For $k\ge2$ the inequality $\log B_0\le60\log(2+k)$ follows from $a_*=2^{90}$ and $k+1<k+2$.
Consequently
$$
 \log S_{2n+2}\le(\log Y)^{1/4+360/10000}\le(\log Y)^{1/3}.
$$
Every difference cancels the box translate and has a representing vector of sup norm at most $2R$.
If all the even intervals were occupied, the $n+1$ positive images would be separated by successive ratios exceeding $S_0^{B_0-1}$.
The cofactors on independent coordinates of a minimal dependence are nonzero integers of modulus at most $(2nR)^n$.
Their sum in absolute value is at most $(n+1)(2nR)^n$, too small for the smaller images to cancel the largest one.
This gives (7) for all differences, including after reversal, recombination and deletion.
In particular $q=S^{o(1)}$, $S^{B_0}=Y^{o(1)}$, $J=o(H_*)$ and $H_*=o(Y/S^{12})$.

For either extreme in (9), all remaining offsets lie in $[0,W]$ after the stated choice of $\theta$.
Cube comparison gives coordinate errors below $1/M$ and hence errors at most $2nR/M\le\eta$ on these offsets.
Since $\log(4nR)=o(\log S)$, the bound $T\le M^n\le S^{45(a_*+2)(k+1)}$ holds eventually.
Then $T^2/\eta=Y^{o(1)}$ and (6) gives $W\ge Y/2$.
Thus $T/2\le\eta W/T$, proving the rounded remainder bound and $TN_1\le2W$.

The zero offset has $b_j=0$, and the terms with that index give $U(0)$ as a nonempty subsum of the shifted evaluation.
Deletion ensures $U(0)\ne0$, while the whole evaluation gives $U(\theta^{N_1})\ne0$.
Combining like powers respects the coefficient length bound at infinity and the coefficient maximum at finite places.
Adjoining $1$ in the cost permits taking positive parts for $U(0)$.
The remainder cost averages to at most $4\eta Wh_0/T$ since $\theta$ is a unit.
Factoring in a splitting field, Jensen and finite Gauss multiplicativity cancel the leading coefficient globally and bound the sum of all root heights with multiplicity by $H_1$.

The relative basis bound applies to the power basis of projective height $(b-1)h(\xi)$ even with denominators.
The fractional ideal generated by the basis contributes minus its log norm to the unnormalized finite sum, and the trace determinant is the square of the embedding determinant, giving the factor two in (8).
Successive adjunctions have degrees at most $d,d,T$, so the pair field costs at most $2D+4\mu$ in normalized log discriminant and each further field costs at most $\log T+2T h(\xi)$ more.
The ratio $\theta^{N_1}/\xi$ avoids zero and one and has the same finite support as $\xi$.
Summing the radical costs of these ratios over the root list gives at most $2H_1$.
Averaging the negative parts in one splitting field gives each individual mean by restriction, so the field contributions involving root heights sum to at most $2T H_1$ before the factor $r^{a_*}$.

For $r=\lceil S^{24}\rceil$ the rounding factors are absolute since $a_*$ is fixed.
After division by $Y/S^{12}$ the term $S^{24a_*}T H_1$ is bounded by
$$
 20 S^{12+24a_*+45(a_*+2)(k+1)-B_0}
       +8q S^{12+24a_*-40(a_*+2)}=o(1).
$$
This also controls $S^{72}H_1$ and $H_1$.
The remaining terms are $O(qY/S^{24})+Y^{o(1)}$ using (5), including the power of $2+D+\log T$.
These estimates prove (9) uniformly over all pair fields, coefficients, deletions and ends, including a constant $U$ and coincident conjugates.

### The case with many central embeddings

The retained powers in (10) cost at most $(H_*/h_0)\max(0,-t_\sigma)$ at infinity and nothing at finite places.
The two pointwise upper bounds in (10) use $t_\sigma>0$.
There the omitted terms gain at least $(Y/S)t_\sigma/h_0$ in the logarithm by (7).
When $|u|h_0\le H_*$, one has $h(Z)\le3H_*+2J\le5H_*<Y$, hence every $c-\sigma Z$ is nonzero by rationality of $c$.
In the identity for $c-Z$ the two tails cost at most a factor two and $e^{|u|t_\sigma}$ after using $|c|\le1$.
Division by the retained denominator loses at most $\log^-|\sigma T_A|$ in the lower bound (11).

If $|\mathcal C|\ge d/10$, passing to its conditional average increases the bounds for nonnegative errors by at most ten.
Using (9) at both upper ends and the bound $Wh_0/S^4$ for the log radius cost in (12) gives $|\log|c||\ll qY/S^4$.
Summing the rearranged identity over positive $t_\sigma$ and dividing by $d$ bounds $|u|h_0$ by this quantity plus $2J+o(Y/S^{12})$.
This is less than $Y/S$, so (7) gives the needed small offset.
In the average of (11) the main term is $Y/S-|u|h_0$ and all losses together are at most $J+\log 2+h(T_A)=o(Y/S)$.
This proves (13).

For the mixed row, $\sigma Z$ belongs to $\mathbb Q(\sigma\alpha)$ and every coefficient of $A^\tau,B^\tau$ belongs to $\mathbb Q(\tau\alpha)$.
Its evaluation is nonzero and the local maximum with one costs at most the transported joint maximum times $\max(1,|\sigma Z|_v)$ with an extra factor two only at infinity.
This gives joint cost at most $J+h(Z)+\log 2$ for the resulting row.
Each embedding of the pair field extends to the normal closure and is determined by the two root images.
The resulting uniform orbit average therefore transports every coefficient along with the roots.
The same vanishing sublists and end can be used throughout one orbit.
Weighting these averages by orbit size divided by $d^2$ gives the independent uniform law on all ordered pairs.

Even when the end depends on the orbit, its distance from every position of $A$ is at most $W$.
For $\tau\in\mathcal C$ the shifted factor from $A$ therefore costs at most $J_\tau+Wh_0/S^4$ in positive log modulus.
In the full product law the restriction on $\tau$ leaves the mean in (13) unchanged in the first coordinate.
This gives a lower bound $(1-o(1))Y/(10S)-J-Wh_0/S^4$ against the uniform upper bound (9).
No independence within a single orbit is required.

### The comparison away from the circle

After orientation the fraction in the positive interval of (14) exceeds $9/20-1/16$ by the positive-part mean.
For any admissible second pair, the two retained heights are at most $21H_*$ each.
Excluding high local costs and small retained values loses a fraction at most $62H_*/\lambda=o(1)$.
At the remaining embeddings the omitted logarithms are bounded above by $\lambda-Y/S^5=-99\lambda$ when the tails are nonzero.
Both relative tail errors have modulus at most $e^{-98\lambda}$, so dividing the two factors of the form one plus an error gives (14) for every nonzero rational $c_1$.

If (15) fails then $|u_1|h_0>Y/S$.
The image map is equivariant since $Z_1\in K_0$ and the conjugate of $\alpha$ determines the embedding on $K_0$.
Its fibers all have the same size $b$.
Their products are units of degree at most $d/b$ and height at most $bh_0$, hence total measure at most $\mu$.
For $b\ge d/10$ the cutoff forces height zero.
Equality of two images writes $(\gamma/\gamma')^{u_1}$ as a product of four transported retained values or inverses, of total height at most $84H_*$.
Multiplication over the fiber gives $b|u_1|h_0\le84bH_*$ since multiplication by a height-zero number preserves height in both directions.
This contradicts the separation.

For $b<d/10$ at least $(d/4)(d/4-d/10)=3d^2/80$ ordered good pairs have distinct images.
One distinct-image orbit thus has good fraction at least $1/40$.
On those pairs the ratio differs from one by at most $2e^{-90\lambda}/(1-e^{-90\lambda})$, giving a mean negative logarithm of the distance at least a positive constant times $\lambda$.
The unit powers contribute at most $2Wh_0$ to the height and zero to the radical, giving $h(z)\le2Wh_0+84H_*$.
The four remaining factors contribute at most $168H_*$ to the radical by counting both signs of their finite orders in the pair field.
Dividing the upper bound from (8) by $\lambda$ gives $O(q/S^{19}+S^{77-B_0})+Y^{-1+o(1)}=o(1)$.
This proves (15) uniformly without comparing $h(c_1)$ to $Y$.

### Rationality and subtraction

For the original rows the distinct good images differ by at most $2e^{-90\lambda}$ since $|c|\le1$.
On each distinct-image orbit the average negative log modulus of the difference is bounded by its height $10H_*+\log 2$.
Summing with orbit weights bounds the number of such good pairs by $o(d^2)$.
The lower bound $|\mathcal G|(|\mathcal G|-b)$ gives $b\ge d/5$ eventually.
This argument includes bounded $d$.

The height-zero fiber product has modulus one, so the positive log sum in that fiber equals half its absolute log sum.
At least $d/10$ members are outside $\mathcal C$, giving the lower bound $dh_0/(20S^4)$.
The leading contribution in (11) is therefore at least $(5-o(1))d\lambda$ per fiber, and charging the entire orbit's losses costs only $o(d\lambda)$.
Enlarging the positive-log count to $b$ on the left preserves the lower bound because the negative part is nonnegative.
All images consequently lie within $e^{-4\lambda}$ of $c$.
The difference of two distinct images has degree at most $(d/b)^2\le25$, so its negative log modulus at any one embedding is at most $25(10H_*+\log 2)=o(\lambda)$.
This excludes distinct images and gives $Z\in\mathbb Q^\times$.

Now (14) gives $0<|c-Z|\le e^{-90\lambda}$.
Combining like powers in $B-ZA$ and deleting zero subsums preserves its nonzero evaluation, and keeping $A$ costs no more than the same joint bound $J+h(Z)+\log 2$.
Each individual row still has at most $q$ positions, which is all the length bound needs.
The support remains inside the original oriented set, so the same $S$ and $\lambda$ apply.
At a good embedding for this new pair, the relative error in (14) changes the log modulus by $o(1)$.
The two retained logarithms cost at most $2\lambda$ and the offset at most $16H_*$ by (15).
This is incompatible with $|\log|c-Z||\ge90\lambda$, proving (4).

### Leading coefficients and descent

For a constant quotient $c\beta$, factoring out $G$ gives $H=\mathcal M(G)+h(c\beta)$ with $\mathcal M(G)\ge0$ and $a=0$.
This yields $Y\le H+h(\beta)$, with $Y^{1-\epsilon}\le Y/2$ for sufficiently large $Y$ at fixed $\epsilon$.

For a nonconstant quotient I checked the common box at the given $H$.
Poisson majorization gives two bounded analytic quotients at each embedding with total Taylor square sum at most two.
The averaged mass therefore admits the shifts of C147 v310 at $\tau=c_0e^{-4H}$.
Retaining successive rank increases before analytic division makes the division triangular on these rows.
At full rank $2s$ the product formula gives a lower bound $-2sH$ for the mean log modulus of the divided determinant.
At least $s$ retained indices are outside the shift set, and any $s$ of these have total mean squared row norm at most $C'\tau s$.
Bounding the others by two and applying concavity gives the incompatible upper bound $-2sH+(s/2)\log(2C'c_0)$ for $2C'c_0<1$, even at $H=0$.
The signed minors at smaller rank give $FV=GU$ with both entries nonzero.
The divided column norms are at most one, and the finite determinant bound uses only the product of column maxima.
Thus $h_{\rm coeff}(U,V)\le2sH$ over the original field with $n,\log(2R)\ll e^{4H}$ and $\log(2s)\ll k^2$.

The order difference and leading quotient are intrinsic even at common zeros.
The Euler evaluation matrix on distinct powers is Vandermonde times an invertible diagonal, giving $i,j<s$.
Since $\theta=(1+t)d/dt$, the leading coefficient of a row of order $r$ is its Euler derivative of order $r$ divided by $r!$.
Hence $a=i-j$ and the factors in the relation are $j!$ on the left and $i!\beta$ alongside $c$ on the right.

Positive measure excludes torsion and Vou96 gives $d h_0>2/\log^3(3d)$.
With $L_1=\log(3dJ_0)$, the bound $T_1h_0\ge2C_1J_0^2 L_1^4$ dominates $2sH+s\log(1+sT_1)+\log s=O((1+\log C_1)J_0 L_1)$ for one absolute choice of $C_1$.
At derivative order $t<r$ the lower internal derivatives already vanish in each block, so the translating monomial contributes only its value.
The remaining integer multipliers cost at most $t\log(1+sT_1)$ at infinity and nothing extra at finite places.
Surviving gaps can only widen, so the cut estimate forces zero partial sums and hence zero block values.
Disjointness handles an identically zero derivative row.
At order $r$ the same expansion removes all lower terms, including the empty induction when $r=0$.
The factorials cost at most $\log(s!)$ jointly and the multiplier costs at most $h(\beta)$ including denominators, giving $J_1$.

After this absorption, every conjugate vector under the subgroup fixing $K_0$ satisfies the same linear equation because both $\alpha$ and $c$ are fixed.
The unique lifts of the pivot coordinate vectors are fixed by that subgroup.
The first evaluation is a nonzero linear functional on the span, so one lift gives both evaluations nonzero.
At rank $p\le2s$ the joint minor height is at most $pJ_1+\log(p!)$ by the local determinant bounds and invariance of each conjugate height.
The common pivot divisor cancels globally.
The term count is at most $2s$, so (16) follows from $\log(2+T_1)\ll D+k^2$ and $s\le\exp(O(k^2))$ independently of the extension degree.

For $J\le Y^{1/2}$ use (4) at $1/2$, and otherwise use $Y<J^2$.
Under the multiplier bound use (4) at $\epsilon/2$ or divide (16) by $Y^{1-\epsilon}$ for $Y\ge1$ to get $Y^{\epsilon/2}\le e^{C_2 k^2}(D+2)$.
Bounded $Y$, including $c=\pm1$, is harmless.
Taking logarithms of (16) in the large-$J$ cases costs only $O(k^2)$ besides the displayed logarithms.
Since $k\log(2+k)\ll(1+H)e^{4H}$, the constant inside the exponential in both estimates is absolute.
For (3) the degree logarithm is $o((\log d)^\delta)$.
Two successive logarithms give $4H+\log(1+H)\ge\log\log\log d-O_{\epsilon,\delta}(1)$.
For $H<\log\log\log d$ the second term is at most $\log\log\log\log d+O(1)$, and larger $H$ already suffices.

### Fixed inputs and source limits

The eight directly cited Claim versions and the two supporting versions C147 v310 and C904 v284 each select a proved decision.
Their mathematical bodies through the last prose line with one final LF match the SHA-256 values in their selected independent reviews.
I checked the bindings and the relevant passages at those versions.
In particular R3348 and R3349 concern the integer statement of v20.
I checked the rational adaptation separately, including the finite cost in (6), the stronger saving in (9) and the two uses of (14)–(15).

I found the local source evidence sufficient at the indicated scopes.
I used Den09 for probability normalization, Hay59 for centered Jensen with boundary zeros, Smy08 and BGH21 for heights and Mil22 for finite Galois theory.
I accept Vou96 Corollary 2 at statement level without checking its determinant proof or numerical verification.

For (8) I used Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, p. 6, with the exponent on p. 10.
Computing the height of $1/(z-1)$ and removing one order at each finite zero leaves the desired infinite mean plus nonnegative finite excess.
The factor $r^{32^{18}}$ multiplies the normalized log discriminant as well as the degree term.
The elementary estimate $h(z)+\log 2$ suffices for bounded $r$ or height below the field threshold.
Above that threshold the covering bound in ND26 U001 allows auxiliary height at most $r h(z)$ for sufficiently large absolute $r$.
The resulting excess bound $6h(z)/r+40r^3(1+\rho_L(z))$ gives (8) by absorbing the constant term into the field error.
This use is independent of the unchecked attribution of the sharper covering constant on p. 7.

ND26 U001, Ser26 U001 and R2334 match the digests recorded in R2337.
I accept the two-step input at the scope of the transcription for Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` and the selected comparisons in R2334.
The range parameters $(2,2,32,r,32^{18},0)$ and width $27$ allow arbitrary field degree.
The point and valuation sets precede the polynomial tests.
The first family gives simultaneous decay on the second set, where the strict weight bound on the elimination coefficients forces the first coordinate to have modulus at most one.
The second family can then clear the constant one, contradicting unitality.
The range and vanishing declarations are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
The reliance on reported external checks includes the build, export fidelity, correspondence to that release and the checkers' trusted foundations.
I used the local inspections and fixed evidence without reopening the primary publications, compiling the formalization, comparing the export myself, replaying kernels or independently proving Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational case](../../claims/Yin_C_G1028_v22.md#origin) | I checked why the integer comparison does not control scalars close to one in modulus. |
| [Finding](#finding) | [One-point statement](../../claims/Yin_C_G1028_v22.md#statement) | I checked (1)–(3), all degrees, orders and signs, and the measure normalization. |
| [Finding](#finding) | [Labelled rows](../../claims/Yin_C_G1028_v22.md#sparse) | I checked (4)–(6), the mixed selection and both bounds for the span. |
| [Finding](#finding) | [All differences](../../claims/Yin_C_G1028_v22.md#gap) | I checked the constants, interval endpoints and preservation of (7). |
| [Finding](#finding) | [Field estimates](../../claims/Yin_C_G1028_v22.md#input) | I checked both inequalities in (8) and the finite support convention. |
| [Finding](#finding) | [Uniform row estimate](../../claims/Yin_C_G1028_v22.md#row) | I checked (9) at both ends over every pair field with moving coefficients. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1028_v22.md#leading) | I checked the height and exterior bounds in (10) and the sign of each loss in (11). |
| [Finding](#finding) | [Central embeddings](../../claims/Yin_C_G1028_v22.md#central) | I checked (12)–(13), transport after deletion and the independent product average. |
| [Finding](#finding) | [Comparison of images](../../claims/Yin_C_G1028_v22.md#images) | I checked (14)–(15) uniformly in the new rational scalar and both fiber sizes. |
| [Finding](#finding) | [Rational quotient](../../claims/Yin_C_G1028_v22.md#rational) | I checked the bounds in each fiber, rationality and the second application after subtraction. |
| [Finding](#finding) | [Single point and descent](../../claims/Yin_C_G1028_v22.md#descent) | I checked the constant case, orders, differentiated blocks, descent, (16) and the return to (2)–(3). |
| [Finding](#finding) | [C1028 v20 Integer case](../../claims/Yin_C_G1028_v20.md#statement) | I compared the integer hypothesis and the role of one chosen point. |
| [Finding](#finding) | [C1028 v20 Labelled rows](../../claims/Yin_C_G1028_v20.md#field) | I checked minimality, coefficient normalization and the changed cost of a denominator. |
| [Finding](#finding) | [C1028 v20 Separation](../../claims/Yin_C_G1028_v20.md#offsets) | I checked the minor bound used to separate all differences in v22. |
| [Finding](#finding) | [C1028 v20 Field terms](../../claims/Yin_C_G1028_v20.md#input) | I checked (8) for arbitrary fields, nonintegral generators and integer parameters. |
| [Finding](#finding) | [C1028 v20 Auxiliary roots](../../claims/Yin_C_G1028_v20.md#row) | I checked simultaneous rounding and the sum over individual root fields. |
| [Finding](#finding) | [C1028 v20 Image pairs](../../claims/Yin_C_G1028_v20.md#images) | I checked equivariance, equal fibers and the orbit distribution for distinct images. |
| [Finding](#finding) | [C1028 v20 Euler derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked the block induction through (15) with a rational scalar. |
| [Finding](#finding) | [C1028 v20 Fixed field](../../claims/Yin_C_G1028_v20.md#descent) | I checked the subgroup fixing the point and the height of its normalized basis. |
| [Finding](#finding) | [C1028 v8 Degree cutoff](../../claims/Yin_C_G1028_v8.md#integer) | I checked the absolute measure threshold in degrees through ten. |
| [Finding](#finding) | [C1028 v8 Field estimates](../../claims/Yin_C_G1028_v8.md#inputs) | I checked the power basis and both forms of the field error. |
| [Finding](#finding) | [C1028 v7 Excess](../../claims/Yin_C_G1028_v7.md#excess) | I checked the two normalized estimates and the field of each average. |
| [Finding](#finding) | [C1028 v7 Source scope](../../claims/Yin_C_G1028_v7.md#sources) | I checked the scope of the two Witt steps and the source qualifications. |
| [Finding](#finding) | [C904 v313 Place weights](../../claims/Yin_C_G0904_v313.md#places) | I checked the extension weights, product formula and nonnegative polynomial height. |
| [Finding](#finding) | [C904 v286 Gaps](../../claims/Yin_C_G0904_v286.md#cut) | I checked the gap inequality for a unit and arbitrary algebraic coefficients. |
| [Finding](#finding) | [C901 v624 Finite excess](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) by subtracting one finite step at each zero. |
| [Finding](#finding) | [C944 v5 Relative basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for fractional ideals and its power basis specialization. |
| [Finding](#finding) | [C944 v5 Root sum](../../claims/Yin_C_G0944_v5.md#minor) | I checked the sum of root heights including multiplicities and constants. |
| [Finding](#finding) | [C904 v309 Common box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shift set, rank contradiction and joint height bound. |
| [Finding](#finding) | [C904 v309 Minors](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and the uniqueness of the basis on pivot columns. |
| [Finding](#finding) | [C904 v284 Initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds on the retained rows. |
| [Finding](#finding) | [C904 v284 Signed relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed relation on a column basis and one extra column. |
| [Finding](#finding) | [C147 v310 Shift bound](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted choice of retained indices. |
| [Finding](#finding) | [Den09 Circle measure](../literature/Den09/Yin_U001.md#mahler-measure) | The integral uses probability arclength and allows logarithmic singularities. |
| [Finding](#finding) | [Den09 Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The root formula includes the leading modulus and all multiplicities. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen in (1.2) applies after removing zeros at zero. |
| [Finding](#finding) | [Smy08 Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | The absolute height divides total measure by the individual degree. |
| [Finding](#finding) | [BGH21 Local orders](../literature/BGH21/Yin_U001.md#normalization) | Integer orders and residue degrees give the finite weights in (8). |
| [Finding](#finding) | [Mil22 Splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | The splitting field gives the orbit sizes, restriction counts and fixed field. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Corollary 2 applies to the nontorsion unit at statement scope. |
| [Finding](#finding) | [ND26 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | Theorem 2.1 gives the asymmetric excess uniformly in the field and parameter. |
| [Finding](#finding) | [ND26 Covering estimate](../literature/ND26/Yin_U001.md#approximation) | The substituted covering bound suffices for the auxiliary height. |
| [Finding](#finding) | [ND26 Witt steps](../literature/ND26/Yin_U001.md#witt) | Both tests use the same point and previously fixed valuation sets. |
| [Finding](#finding) | [ND26 Uniformity](../literature/ND26/Yin_U001.md#conclusion) | The small-height case and the large-height calculation give the same uniform bound. |
| [Finding](#finding) | [Ser26 Range](../literature/Ser26/Yin_U001.md#parameters) | The range lemma allows arbitrary degree with the specified discriminant threshold. |
| [Finding](#finding) | [Ser26 Test order](../literature/Ser26/Yin_U001.md#chain) | The first test gives simultaneous decay and the second gives vanishing of one. |
| [Finding](#finding) | [Ser26 Verification](../literature/Ser26/Yin_U001.md#verification) | The recorded build and external checks retain their stated trust assumptions. |
| [Finding](#finding) | [ND26 U003 Tower identity](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | Only the discriminant tower identity is used for the relative basis estimate. |
| [Finding](#finding) | [R2334 finding](Yin_R_G2334_v1.md#finding) | The recorded specialization identifies the two intermediate declarations at the pinned release. |
| [Finding](#finding) | [R2334 evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the scope of the export comparisons and the limits of the reference traversal. |
| [Finding](#finding) | [R2337 finding](Yin_R_G2337_v1.md#finding) | I matched the source units and R2334 to the digests of the inspected inputs. |
| [Finding](#finding) | [R2337 evidence](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the absolute cutoff, uniform field error and verification assumptions. |
| [Finding](#finding) | [R2358 evidence](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | The relevant review covers the root sum and the relative trace determinant. |
| [Finding](#finding) | [R2861 evidence](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | The reviewed construction uses the actual joint height at all embeddings. |
| [Finding](#finding) | [R3348 finding](Yin_R_G3348_v1.md#finding) | I checked the exact v20 input and its independent coverage of the one-point argument. |
| [Finding](#finding) | [R3349 finding](Yin_R_G3349_v1.md#finding) | I checked the second v20 finding for the derivative and fixed-field steps. |
