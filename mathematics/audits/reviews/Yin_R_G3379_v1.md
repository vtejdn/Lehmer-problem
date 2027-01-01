---
author: Yin
---

# Integral inverse branches and simultaneous capacity bounds for a rational map

## Finding

I found no unresolved gap in the full statement and argument of [C1032 v4](../../claims/Yin_C_G1032_v4.md#statement), including (1)–(7), the substitution comparison and both degree-ten bounds.
This finding concerns the fixed working file with SHA-256 `CFBC662A7DED3DAA2CC2ED6639D9C95567C8B9E5FCFE7EB3C6B5CD4416D1E904`.
I performed this review at 2027-01-01T16:47 UTC as an isolated agent for Sheng Yin, the record author, with no role in developing or repairing the proof.
I first read the candidate and the relevant mathematical bodies of its cited inputs with assessment sections withheld and formed my findings before consulting fixed input decisions, review findings and source evidence.
I received no proposer discussion or defense.
I checked the cited arguments at the interfaces below and used no parallel candidate or prior verdict on this proof.
I used the supplied delegation and startup facts and consulted no profile, development notes or coordination lists.

### Normalized coordinates and the two field tests

The two distinct rational points determine a coordinate over $K$ up to scaling.
The zero at the origin is simple, so scaling this coordinate by the current derivative gives derivative one.
The only pole of this coordinate is the other chosen point of the zero fibre.
The map has a simple zero there, which forces reduced numerator and denominator degrees $n-1$ and $n$, including a constant $A$ for $n=2$.
The two constant terms after dividing out $T$ in the numerator agree by the derivative condition and can both be made one.

Locally, write $Y=T_i(X)$ and $V=cb_nXY$ as in the proof.
Multiplication of the annihilating equation by $(cb_nX)^{n-1}$ gives the stated monic relation for $V$.
Membership in the formal fraction field gives one denominator $C$ for the first $n$ powers, and the relation propagates it to every power.
For the first nonzero coefficient $c_*$ of $C$, the inequalities $v(c_*)+m v(V(0))\ge0$ for all positive $m$ force $V(0)$ to be integral.
The binomial expansion and divisibility by $X^m$ preserve the same denominator for every power of the shifted tail.
Iteration gives integral $V$, so removing $X$ bounds the coefficient valuations of $Y$ below.

Discreteness now gives a minimizing coefficient $b$.
For $h=Y/b$, reduction has finite order $q\ge1$.
After common scaling of the pair for $R_i(bZ)$, substitution of $\bar h$ multiplies the initial order of every nonzero reduced polynomial by $q$.
At least one reduction survives, and $\bar U(\bar h)=X\bar W(\bar h)$ forces both to survive.
The orders after substitution differ by one, so $q=1$ and $1/b$ is a unit.
This uses no restriction on the residue characteristic or ramification.

Reversion with unit linear coefficient gives integral $A/B$.
The polynomial Bézout identity bounds the valuations in $1/B$ below.
Normalizing by minimizing coefficients and multiplying in the residue power series domain shows that the minima of $B$ and $1/B$ add to zero.
Both are nonpositive by their constant terms, so both vanish and $A$ is integral as well.
Conversely the implicit equation determines each new coefficient of $Y$ over the ring with multiplier one.
This proves (1) locally, and passing from a global fraction to all local rings and intersecting the coefficient conditions proves it globally.
Only primes over divisors of a common integer denominator can fail.
A valuation upstairs restricts to a positive multiple downstairs, so the test ascends and descends at each prime above the given one.
An invertible fractional linear change acts both ways in the field containing $K(X)$ because a nonconstant inverse cannot annihilate its denominator identically.
This allows Laurent series and proves independence of the second point through (1) for each normalized chart.

For (2), $R_i(Y)=X$ makes $Y$ transcendental over $K$.
Coprimality and linearity in the independent variable give the degree formula by primitivity, hence $[K(Y):K(X)]=n>1$.
For $Z$ outside $K(X)$ in $K(Y)$, the cross products have no one-variable factors or spurious pole solutions.
Their gcd is symmetric up to a scalar and has simple roots in the first variable by separability of the map equation.
The simultaneous solutions are transcendental over $K$ and give precisely the embeddings fixing $K(X,Z)$.
Thus both degrees are $\ell=[K(Y):K(X,Z)]$, and the monic gcd is the minimal polynomial over that field.
A nonconstant coefficient $J(Y)$ lies in $K(X,Z)$ and satisfies $\ell\le [K(Y):K(J(Y))]=\deg J\le\ell$ by the tower law and the degree in $Y$.
Hence $K(X,Z)=K(J(Y))$.

For a degree-$m$ map the reciprocal chart contributes $2m-2-\deg(U'V-UV')$ at infinity, and the local determinant order is $e-1$ also at a pole by differentiation of the reciprocal.
Hence an outer factor of degree greater than one ramifies somewhere.
If $\ell>1$, every preimage under the inner factor of such a ramification point would ramify over one value of the composite.
Simple branching forces a singleton of inner multiplicity one, contradicting total inner multiplicity $\ell$.
Consequently any such $Z$ generates $K(Y)$ over $K(X)$.
Taking $Z$ in the intersection forces $Y\in\mathcal F_D$, and conversely $Y$ itself witnesses (2) under (1).
The stated $F(Y)$ is an admissible witness.

### Counting and continuing the labelled inverses

The degree condition gives full conjugacy classes of size $d$ for the two powered lists.
Their maximum moduli are distinct since the maximum root modulus exceeds one, and symmetry gives integer coefficients.
Squarefreeness, $H(0)=0$ and the branch hypotheses therefore give exactly $2Nd$ finite nonzero simple branch values at every embedding.
The total ramification count yields $n=Nd+1$.

At each embedding, transport on the projective source identifies all labels on the same initial slit disk.
The displaced radii stay in disjoint sectors for different rays, and the local square coordinate makes each transported circuit a transposition.
Matching the unramified local inverses on a subdivision of a path or a fixed-endpoint homotopy justifies this transport.
A fixed label reaches a regular preimage, whose local inverse agrees on the connected outward-slit neighborhood and glues both sides.
Continuation over compact subintervals reaches the next point with the original approach still available.
Iteration removes the slit up to the first moving circuit, or all the way to the boundary if every circuit fixes the label.
The first moving point inverts to the outermost moving endpoint on that ray.
A point on the boundary of the disk in the $X$-plane is already excluded.
The pole of the normalized coordinate lies over zero and the section there has the other label, so it remains holomorphic also at $z=\infty$.
Every selected endpoint moves its label, giving multiplicity at most two in (6) even for coincident numerical series in different charts.

### Determinants, embeddings and a common disk

The nonzero series $T_i/X$ is nonrational by the degree calculation, and its leading Hankel determinant of size $h$ is exactly $\Delta_h$.
I also checked the recurrence argument over $K$ starting at size zero.
For the monic orthogonal polynomial of degree $k$, vanishing of every further moment gives rationality.
At the first nonzero moment of index $q\ge k$, the mixed block vanishes through index $q-1$ and the complementary block has a nonzero constant anti-diagonal with zeros before it.
This gives a larger nonsingular size $q+1$.

The positively oriented integral extracts $\sigma f_{j+1}$ from the coefficient of $z^{-1}$.
The double permutation expansion gives the squared Vandermonde and divisor $h!$.
Its maximum has exponent $h(h-1)$ on the finite diameter, and the remaining log bound is $O_\Gamma(h\log h)$ for fixed data.
Filling the Jordan curve preserves each maximum by the maximum modulus principle one variable at a time.
The radially contractible inverted domain gives a simply connected exterior, so scaling the normalized exterior map by precomposition gives curve capacity $r\operatorname{cap}K_{i,\sigma}(t)$.
The limit in $h$ precedes $r\downarrow1$.
For each fixed $i$ the same nonzero algebraic integer determinants work at all embeddings, counting both members of complex pairs.
Their absolute norms are at least one, so the finite sum of the upper limits gives the lower bound in (3).
Different labels can use different subsequences.

For a single slit of logarithmic length $v\ge0$, the scaled Joukowski image excludes an interval of length $4\cosh^2(v/2)$.
The difference between the disk Green function and each one-slit Green function is nonnegative on the common exterior by the maximum principle.
On every boundary piece one such difference already equals the disk Green function, and the logarithmic singularities cancel at infinity in the comparison with the union.
The minimum principle gives (SC2) in the asserted direction, with equality for the disk alone.
This yields the upper bound in (3) for $t\ge0$, including every selected neutral or contracting endpoint outside the disk.
Summing only after the individual norm estimates and using (6) proves (7) and the first inequality of (4) for $t>0$.

### Substitutions and constants

The constant and leading coefficients of $H^\sigma-x^{-a}$ give reciprocal product modulus $|\sigma h_N||x|^a$.
The rational polynomial $P$ supplies the same full list at each embedding, so one may fix $x,a$ while averaging over all $N$ preimages and all embeddings.
The excess in mean log radius over $a u_x/N$ is $\log|\mathrm N_{K/\mathbb Q}h_N|/(N[K:\mathbb Q])\ge0$.
Convexity and monotonicity of $g$ give the first substitution comparison after restoring the multiplicity $N$.
On the positive half-line $g''(v)=1/(2\cosh^2(v/2))$, so the stated integral for $g(v)/v^2$ decreases.
For $v\le0$ both sides of $N^2g(v/N)\ge g(v)$ vanish.
With $v=Nt+a u_x$ the factor $N^2$ accounts for both the multiplicity and the change from $2/t$ to $2/(Nt)$.
Thus optimizing the full sums cannot improve the identity substitution bound, with no assertion about realizability or individual selected sets.

For $H=X^N$, each pair supplies $N$ distinct points of log radius $a u_x/N$ for every $N\ge1$.
Using $g(w)\le w_+^2/4$, the full squares in (7) have zero linear term by the unit product, quadratic coefficient $Nd$ and constant $10E/N$.
Replacing $u_x$ by its positive part gives linear coefficient $6\mu$ and constant $10E_+/N$.
Minimizing the two quadratics on $t\ge0$ proves (5), including $s=0$ and $s\le6\mu$, since (7) holds also at zero.
Reciprocity gives $E=2E_+$ and $E_+\le\mu^2$.
No parity assumption enters.

### Exact example and scope

I expanded the trace quintic of C858 v20 both at $X+X^{-1}$ and at $2+w$ and recovered the displayed polynomial and all six shifted coefficients.
Modulo two its values at zero and one are one and its remainder modulo $u^2+u+1$ is $u$, excluding all possible smaller factors of degree at most two.
The six test values in order are $-1,3/32,-1,3,-1,159$.
They isolate four trace roots in $(-2,2)$ and one above two.
A negative conjugate of $u^2-4$ precludes a square in the totally real trace field, giving the irreducible quadratic lift and the stated signature.
Moving either conjugate in a putative power collision to the unique exterior root rules out every collision.

I checked all decimal comparisons by exact rational arithmetic.
The shifted polynomial at $1/110$ equals $-10741979489/16105100000$.
At $a=1.1763$ the excess of $w$ over $0.02642$ is $961/294075000$.
At $w=0.02642$ the sum of the linear, quadratic and cubic terms exceeds one by $9515013923/125000000000000$.
Thus $1.1<\alpha<a<85/72<e^{1/6}$ by the positive exponential series.
Since $\mu=\log\alpha$, the bound $s^2<800/36<25$ gives $s\le4$ for every $N$.

For $N=1$ the inequality $r=1.19<1.1^2$ removes both contracting terms, leaving sixteen unit moduli and the two expanding terms.
The margins in $ra^2<1.6466$ and $1.6466^2/r<2.2784$ are $0.0000187889$ and $111/29750000$.
The function $q$ is nondecreasing there since $4q'(y)=1-y^{-2}$.
The upper bounds for $q(r),q(1.6466),q(2.2784)$ exceed their exact values by $71/11900000$, $3621/164660000$ and $263/3560000$, respectively.
The successive rounding margins in the four squarings are $0.0000023919$, $0.0000077424$, $0.0000162816$ and $0.00000624$.
The product of the three final upper bounds is exactly $1.41571926753$, below $r^2$ by $0.00038073247$.
Hence $s\log r<4\log r$ gives $s\le3$.

The total logarithmic Mahler measure uses the natural logarithm of the absolute leading coefficient, all root multiplicities and the empty root sum for constants.
After removing monomial factors, centered Jensen at radius one adds the interior corrections to the logarithm of the absolute constant term, with integrable boundary zeros contributing zero correction.
At each bounded degree the coefficient bounds at measure at most $\log 2$ give a finite set containing the constant $2$.
Failure of the gap therefore supplies infinitely many strict decreases of the minimum positive measure down to zero.
Integrality and strict decrease force a monic unit after sign normalization, and additivity excludes reducibility.
For sufficiently small positive measures Smyth's strict threshold gives reciprocity.
If a power lowered the degree, the relative norm to the power field $L$ would be a lower-degree unit $\gamma$ of positive measure $\mu/[L:\mathbb Q(\gamma)]$ because extensions of each embedding of $L$ have equal root modulus.
This contradicts strict decrease even at equality of measures.
Consequently along the indicated shrinking records (5) gives $s/\sqrt d\le\sqrt{80}\,\mu\to0$ for arbitrary monomial degrees, and the proposed absolute lower count would imply $\mu\ge c/\sqrt{80}$.
Realizing such marked maps remains open here.
This intermediate review makes no Task determination.

### Source evidence

I checked the cited local source records and the relevant selections in the fixed dependencies against the uses above.
I accept the classical capacity identities at the recorded Dim19 statement scope and the BNZ22 criterion at the recorded field and indexing scope.
R1074 covers BNZ22 pages 4–6 and R1086 records its check on pages 5–6.
The centered Hay59 formula and proof treatment of boundary zeros support the root sum derived in the Den09 unit.
The Mil22 and For19 references identify results whose required instances are proved locally.
I relied on the local inspections for the external editions and passages and performed no new audit of the originals or their general proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1032 v4 statement](../../claims/Yin_C_G1032_v4.md#statement) | I checked all hypotheses, (1)–(5), their quantifiers and both example bounds. |
| [Finding](#finding) | [Scope of the construction](../../claims/Yin_C_G1032_v4.md#origin) | I distinguished the character comparisons from the two proof mechanisms used here. |
| [Finding](#finding) | [Source coordinates](../../claims/Yin_C_G1032_v4.md#coordinates) | I checked the derivative scaling, degrees, inversion and fractional linear changes. |
| [Finding](#finding) | [Local denominator](../../claims/Yin_C_G1032_v4.md#local) | I checked the common denominator, coefficient bound and reduction for every finite prime. |
| [Finding](#finding) | [Polynomial recovery](../../claims/Yin_C_G1032_v4.md#coefficients) | I checked both recursions, the valuation minima, globalization, chart independence and extension. |
| [Finding](#finding) | [Field intersection](../../claims/Yin_C_G1032_v4.md#fields) | I checked the two-generator calculation, ramification obstruction and both implications of (2). |
| [Finding](#finding) | [Branch count](../../claims/Yin_C_G1032_v4.md#count) | I checked orbit disjointness and the complete degree count at every embedding. |
| [Finding](#finding) | [Meridians](../../claims/Yin_C_G1032_v4.md#paths) | I checked the projective labels, successive gluing, pole exclusion and (6). |
| [Finding](#finding) | [Capacity at a marked point](../../claims/Yin_C_G1032_v4.md#determinants) | I checked nonvanishing, contour limits, the norm and both bounds in (3). |
| [Finding](#finding) | [Sum on one map](../../claims/Yin_C_G1032_v4.md#sum) | I checked (7), the count in (4) and both optimizations in (5). |
| [Finding](#finding) | [Substitution bounds](../../claims/Yin_C_G1032_v4.md#substitution) | I checked the products, joint averaging, scaling and optimization in (4). |
| [Finding](#finding) | [Lehmer polynomial](../../claims/Yin_C_G1032_v4.md#example) | I checked the algebraic input, every rational comparison and both integer cutoffs. |
| [Finding](#finding) | [Limits of the implication](../../claims/Yin_C_G1032_v4.md#limits) | I checked the source roles, strict record application and unresolved construction. |
| [Finding](#finding) | [C1032 v1 character setting](../../claims/Yin_C_G1032_v1.md#statement) | I checked the contextual reference to restrictions on integral radical products. |
| [Finding](#finding) | [C1032 v2 character setting](../../claims/Yin_C_G1032_v2.md#statement) | I checked the contextual comparison with successive prime powers. |
| [Finding](#finding) | [C1032 v1 denominator induction](../../claims/Yin_C_G1032_v1.md#characters) | I checked the induction on successive tails with one formal denominator. |
| [Finding](#finding) | [C1032 v1 norm argument](../../claims/Yin_C_G1032_v1.md#capacity) | I checked the same nonzero indices at all embeddings for one germ. |
| [Finding](#finding) | [C1032 v1 source scope](../../claims/Yin_C_G1032_v1.md#limits) | I checked the recorded Dim19 and BNZ22 passages for this number field comparison. |
| [Finding](#finding) | [C944 v11 local degrees](../../claims/Yin_C_G0944_v11.md#orders) | I checked (3) in both charts and its use for unequal presentation degrees. |
| [Finding](#finding) | [C977 v1 rational parameter](../../claims/Yin_C_G0977_v1.md#parameter) | I checked the primitive degree equation and the symmetric gcd argument over the given field. |
| [Finding](#finding) | [C1033 v2 powered lists](../../claims/Yin_C_G1033_v2.md#germs) | I checked separation of the two full conjugacy classes. |
| [Finding](#finding) | [C1033 v2 based circuits](../../claims/Yin_C_G1033_v2.md#paths) | I checked the approach paths and the first moving point on each ray. |
| [Finding](#finding) | [C1033 v2 moment argument](../../claims/Yin_C_G1033_v2.md#capacity) | I checked the nonsingular block induction over the coefficient field. |
| [Finding](#finding) | [C855 v2 capacity argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1)–(SC2) for the common disk and (SC6)–(SC7) for the shifted determinants. |
| [Finding](#finding) | [C855 v2 capacity conventions](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked Dim19 v1, Section 3, pages 12–13, for transfinite diameter and the exterior coefficient. |
| [Finding](#finding) | [C858 v20 Salem input](../../claims/Yin_C_G0858_v20.md#input) | I checked the trace lift, signature and full degrees of all positive powers. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) with all integer competitors, reciprocity and the degree of powers. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the lower-degree norm step used for strict records. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers solely for the scope of the record implication. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime ideal exponent convention in Section 2, page 4. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm in Section 1, pages 1–2. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient and multiplicities in the local deduction. |
| [Finding](#finding) | [Hay59 electronic edition](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary treatment in Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Mil22 Kea Books edition](../literature/Mil22/readme.md#subfield) | I checked attribution to Theorem 9.19 and Lemma 9.24 on pages 153–154 and the proof locator on page 155. |
| [Finding](#finding) | [For19 v1](../literature/For19/readme.md#edition) | I checked the attribution of the integrated determinant identity to page 2, (1.7). |
| [Finding](#finding) | [R1074 Hankel source check](Yin_R_G1074_v1.md#hankel-all-place-whole) | I checked the BNZ22 v3 Section 2.2 field convention and Corollary 2.3 applied to the shifted series. |
| [Finding](#finding) | [R1086 original source passages](Yin_R_G1086_v1.md#original-source-checks-and-limits) | I checked the recorded Dim19 v1 Section 3 capacity normalization and the BNZ22 v3 determinant indices. |
| [Finding](#finding) | [R1086 capacity comparison](Yin_R_G1086_v1.md#raw-p2-whole) | I compared the Green function and contour checks only for the four cited formulas in C855 v2. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the eventual monic irreducible units. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope of the published pages 169–175 used by C933 v35. |
| [Finding](#finding) | [R515 norm check](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the recorded self-review for the norm identity. |
