---
author: Yin
---

# Truncated coefficient heights at simple poles and the cost of phase moments

## Finding

I found no mathematical gap in (3), (5) or the cardinality consequence of [C1028 v21](../../claims/Yin_C_G1028_v21.md#statement) under their stated hypotheses and at the evidence levels below.
The large-modulus proof of (3) for general coefficients uses the asymmetric estimate with its reported verification assumptions.
The explicit size argument and the entire phase conclusion are independent of that estimate.
These are necessary conditions on the given data.
The proof supplies no low-cost construction for a sequence of positive measures tending to zero and gives no Task verdict.

I completed this intermediate review for Sheng Yin at 2027-01-01T14:52 UTC as a delegated Codex reviewer in a fresh isolated context.
I took no part in developing or repairing the proof.
I checked the entire 19,411-byte working file `mathematics/claims/Yin_C_G1028_v21.md` at SHA-256 `984EA80DDBAC7A52554CAF05F01E2CB2B94B9DC5F536AC1C66ED0BAFC35A6C3B`.
I received the fixed input, objective, review questions and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld.
I then compared the relevant decisions, earlier findings and bindings, and local source evidence with the uses in this proof.

### Normalization and uniformity

The circle mean uses probability arclength and natural logarithms.
Removing the monomial at zero and adding the interior corrections to the logarithm of the remaining constant coefficient gives $\log|b|+\sum_i\log^+|z_i|$, with multiplicities and integrable logarithmic boundary singularities.
In particular each root of $P$ is a nontorsion unit of height $h_0=\mu/d$.
At a prime above $p$, the integer valuation and the factor $\log\mathrm N\mathfrak p$ together give the local degree weighting for the absolute value extending $|p|_p=p^{-1}$.
Relative ramification and residue degrees therefore give field invariance and $\sum_{\mathfrak p\mid M}\omega_{\mathfrak p}a_{\mathfrak p}=u$.
The same normalization gives $h(c^{-1})=h(c)$ even for nonintegral $c$.

Factoring out $G$ at every place expresses $H$ as the absolute polynomial height of $G$ plus the mean positive logarithm of the quotient at infinity and its positive finite Gauss costs.
Polynomial height is additive by the circle integral and multiplicativity of primitive reductions.
It is nonnegative by the leading coefficient bound and product formula.
All roots are poles of the same quotient, so after a Laurent shift $P$ divides $G$ and $H\ge\mu$.
This also covers unreduced presentations.

For fixed $\delta,\epsilon,A_0$, an unbounded deficit in (3) gives a sequence with $d\to\infty$ and $\kappa^2=e^{8H}=o(\log x)$, since $\log\log\log d=\log\log x$.
One modulus regime occurs on an infinite subsequence.
The common box applies to this nonconstant quotient over the given field.
In C904 v309 the row selection precedes analytic division, so all maximal minors scale by the same triangular determinant at each embedding.
Let $s$ be the size of the shift set.
At full rank the bound on the exterior row mass with shift parameter $c e^{-4H}$ would give a mean log absolute determinant strictly below $-2sH$ for sufficiently small absolute $c$.
The resulting relation by minors has joint coefficient height at most $2sH$ with $\log s=O(\kappa^2)$ and dimension and log radius $O(\kappa)$.
In particular $s=x^{o(1)}$ in upper bounds, uniformly in the coefficient field.

### The integer relation and the additional poles

In the explicit range, C1028 v19 first descends the denominator by normalizing pivot columns in the span of its conjugates.
All rows remain divisible by the rational polynomial $P$.
An integral row on the original positions has log length at most $J_0=1+\log s+\log(s!)+2s^2H$.
In a minimal vanishing subsum each gap of size $b$ satisfies $b\mu\le dJ_0$ by the nonzero integer norm of the shifted upper part evaluated using both sides of the gap.
This gives $W_0=(s-1)J_0/\mu\le x^{3+o(1)}$ by Vou96, Corollary 2.

Choosing a minimally dependent subset of these powers over $\mathbb Q$ gives a stronger nonvanishing property.
After translation, every nonzero rational combination supported on a proper subset of the positions of $L$ is nonzero at $\alpha$.
In particular $XL'$ has this property, so $P$ occurs exactly once.
The signed evaluation minors on independent rows are a common algebraic integer multiple of the primitive vector, by coprimality of its entries.
Averaging the row bounds over conjugates gives $\log\ell(L)\le J_1=\log(s!)+(s-1)^2J_0$.
The degree cost in the log norm is at most $dW_0\mu$, giving $J_2=J_1+(s-1)J_0=x^{o(1)}$ for the proper subsums.

For $B=\lfloor M^{1/(2s)}\rfloor$ the cube argument gives $1\le j\le B^{s-1}$ and residues $r_i$ of $je_i$ modulo $M$ with $r_0=0$ and $|r_i|\le M/B$.
If all vanish, $M/\gcd(M,j)>W_0$ divides every exponent, contradicting full degree for that positive power by $\deg L\le dW_0$.
The modified coefficients $r_i b_i$ thus give a nonzero value by rational minimality.
Congruence to $jXL'$ bounds the truncated valuations of the actual derivative even when $j$ is a nonunit.
The modified length is at most $M\ell(L)/B$, so the log norm is at most $d(u-\log B+J_2)$.
Since $s(J_2+\log 2)=o(u)$ this proves (6) with the content of $L'$ included.

I checked the multiplicity argument of v19 before any use of individual residue heights.
For a projected denominator factor with excess multiplicity over the lift of $L$, a specialized zero of multiplicity $j$ shared with another geometric factor contributes at least $j$ to the radical quotient.
At an unshared zero the pole order exceeds the order from $L$, impossible on $\Omega$ and charged at least $j$ times the point height elsewhere.
Thus the two projection errors and the other pole budget bound the height of each such factor by $2x^{-10}+A_0(\log x)^{-3/2}$.
The product of the three lifts has diameter at most $6\sqrt n R$ in the box notation of v19 and log length parameter at most $1+4sH+J_1+3\log s$.
Consequently $\log(2+Z)=O(n\log x)=o((\log x)^{3/2})$, and the directional lower bound $\log 2/(192\log(2+Z))$ excludes rank at least two.
In rank one the entire product in a direction divides the polynomial on the line through a fixed denominator exponent.
Each line needs a second position, so there are at most $s-1$ directions and each divisor retains its multiplicities in a polynomial of degree at most $Z$ with at most $s$ terms.

### Orders, truncation and the finite sum

The replacement vector preserves every signed difference of size at most $T_0$ on the lifted positions and keeps larger differences larger in modulus.
It translates each connected block, including the positions of $L$ since $dW_0<T_0$.
The vector bound gives $\log(2+N/d)\le 2x^{\delta/3}$ and each oriented direction has $1\le T_i\le N$.
Further cancellation only reduces the denominator, giving $D_*\mid (L/P)D$ once the simple poles have been preserved.

For each row separately the order at a nonzero point is less than $s$ by the Vandermonde determinant on its exponents.
In the induction on Euler derivatives all terms differentiating a translating monomial vanish by earlier block vanishings.
The remaining multipliers use offsets at most $sT_0$.
The gap test follows by bounding a nonzero prefix at infinity from the two sides, gaining $b h_0$ across a gap of length $b$ after averaging, and using the coefficient maximum at finite places.
Here $\log(1+sT_0)=O(x)$ and $T_0h_0\gg (1+u)x^7$.
This forces blockwise vanishing at every lower order for both translation lists, also for an identically zero derivative row by disjoint supports.
Each order equals the minimum of the block orders, so the simple poles survive on all of $\Omega$.

Only for $h(c_\gamma)\le u$ do we need to preserve the leading identity.
For denominator order $l$ the identity is $c_\gamma\theta^l V(\gamma)=Ml\theta^{l-1}U(\gamma)$ with $\theta=X\,d/dX$.
The factor $l$ comes from the ratio of factorials in the coordinate $X=\gamma(1+t)$.
The extra height cost $h(c_\gamma)+u\le2u$ still fits the displayed gap test of v21 with its $\log(2s^2)$ allowance.
Hence this identity holds on each block and after translation at that particular point.

With primitive local denominator the least clearing exponent $r_{\mathfrak p}$ measures the positive Gauss cost of the new quotient in units of $\log\mathrm N\mathfrak p$.
The unchanged coefficient lists give its weighted sum at most $H$ using the original pair.
The local quotient of $(L/P)D_{\mathfrak p}$ by $D_{*,\mathfrak p}$ is integral by multiplicativity of the Gauss norm.
At a retained point the equality $MN_{\mathfrak p}(\gamma)=c_\gamma\gamma P'(\gamma)D_{*,\mathfrak p}(\gamma)$ therefore gives the lower bound in v21 with loss $\max(0,v_{\mathfrak p}(c_\gamma))$ in addition to $r_{\mathfrak p}$.
The valuations of $L'(\gamma)$ and $D_{\mathfrak p}(\gamma)$ are nonnegative and the required lower bound is at most $a_{\mathfrak p}$, so separate truncation works even at a zero of $D_{\mathfrak p}$.
The weighted positive valuation loss is bounded by $h(c_\gamma^{-1})$.
On the complement the trivial lower bound costs exactly $u$ per point, including all primes above $M$ together.
Summing gives (7), with the equality case $h(c_\gamma)=u$ covered.

For the product $D$ the evaluation map has cokernel length $v_{\mathfrak p}(\Delta)$ before reduction, where $\Delta$ is the Vandermonde determinant.
Using $D^k$ modulo the $k$th power of the local modulus multiplies the target length by $k$, while filtration by the powers of $D$ bounds the source length by $k$ times the single-factor length at that larger modulus.
The cokernel remains a quotient of the original cokernel.
Taking $k=\lceil x\rceil$ thus costs at most $(dx+2(d-1)H)/(2k)=O(d)$ once, before subadditivity over directions.
The empty product costs zero.

In v10 (8)–(10) the inputs are $F=L$, $W=W_0$, norm parameter $J_2$, modulus $M^k$ and $B_0=\lceil\exp(x^{\delta/2})\rceil$.
The global estimate uses one whole sparse multiple in each direction.
After a splitting field extension, the primitive factors for nonunit roots reduce to units in the quotient modulo the maximal ideal since $X$ is invertible.
They remain invertible modulo each prime power, so the local estimate applies to the remaining unit roots.
Only the two width terms acquire $k$ from $\log(M^k)$.
After division by $du$ their logarithms are at most $-x+x^{\delta/2+o(1)}$ and $-x^{\delta/2}+2x^{\delta/3}+x^{o(1)}$.
The remaining term is at most $x^{-\delta/2+o(1)}$.
Each bound is $o(s^{-2})$ even at $\delta=1$.
Together with $s(H+1)/u+s u^{-\epsilon}=o(1)$ this leaves a total error $o(du/s)$ against the saving $du/(3s)$, a contradiction.

### One point and the size of the descended coefficients

In the remaining regime $\mu\le\mu_0$ and $\log u\ge x^{\delta/3}/2$ eventually.
Some truncated summand is at most its allowed mean $u^{1-\epsilon}<u$.
At that point $\gamma$ the untruncated height satisfies the same bound.
No Galois compatibility of the assigned coefficients is required.

The order and sign in v20 (1) are both $-1$ with multiplier $c_\gamma$.
Inversion keeps the joint height, gives order one and replaces the multiplier by $c_\gamma^{-1}$.
For the resulting rows of orders $i,j$ the first nonzero Taylor coefficients give $j!\theta^i U(\gamma)=M i!c_\gamma^{-1}\theta^j V(\gamma)\ne0$.
The block argument of v20 at $T_1$ uses only each row's lower derivatives, with the height test there supplied by $h_0\gg 1/(d\log^3(3d))$.
The multiplier enters after this step and costs its height once.

In a finite normal closure the subgroup fixing $K_0=\mathbb Q(\gamma)$ preserves the resulting relation.
Normalizing a basis of the conjugate span on pivot columns makes every entry fixed by that subgroup.
If every normalized first row polynomial evaluated to zero, the entire span would have zero first evaluation, contrary to the displayed relation.
A selected pair therefore satisfies $B(\gamma)=M A(\gamma)\ne0$ over $K_0$.
The determinant bound at rank at most $2s_0$ gives precisely the $2s_0J_1+\log((2s_0)!)$ cost in v21, with the term count covered by $\log(4s_0)$.

Here $k=O(\kappa)$, $s_0=\exp(O(k^2))$ in upper bounds, and $\log(2+T_1)=O(1+x+k^2)$.
Since $1+x=u^{o(1)}$, the full bound is $J\le u^{1-\epsilon+o(1)}+u^{o(1)}\le u^{1-\epsilon/2}$ eventually.
The absolute multiplier of $\log(2+h(c_\gamma))$ in the conclusion of v20 could consume all of $\log u$ for small fixed $\epsilon$.
I checked the estimates preceding that conclusion with the new $J$ throughout.

### The row field

Split the labelled relation into minimal vanishing sublists.
At least one is mixed since the full first evaluation is nonzero.
Within it every nonempty selection from a single row stays nonzero under simultaneous transport of the point and coefficients.
Deletion can only decrease the local maxima, and scaling one retained coefficient to one makes all the logarithmic costs of v20 (6) nonnegative with weighted sum at most $J$.
Evaluating from the common minimum gives $u\le J+W_1h_0$.
For every genuine gap the nonzero prefix costs at most $u+J$ before the gap saving, since $M$ is integral.
Thus $W_1h_0\le(q-1)(u+J)\le2qu$ and $W_1\ge u/2$ using $h_0\le1$.

Write $a_*=32^{18}$.
Since $k^2=o(\log x)$, $e^{20k}=x^{o(1)}=o(\log u)$.
The largest $\log S_i$ is $O(e^{20k}L_*)=o(\log u)$ and $\log q=O(k^2)=o(\log S_0)$.
With $\eta=S_0^{-a_*-6}$ the simultaneous approximation gives $T\le\lceil 2n_0R/\eta\rceil^{n_0}$, hence $\log T=o(\log u)$.
Rounding $W_1/T$ to $M_1$ costs at most $T/2$ in each reconstructed exponent, absorbed by $\eta W_1/T$ since $T^2/\eta=u^{o(1)}$.
In particular $TM_1\le 2W_1$.

The auxiliary polynomial $U$ of v20 has degree at most $T$, nonzero constant coefficient by minimality and nonzero value at $\gamma^{M_1}$.
The offsets cost at most $4\eta W_1h_0/T$ on average since the mean absolute log radius is $2h_0$.
The finite costs are bounded by the original maxima because $\gamma$ is a unit.
Thus $h(U(0))$ and the sum of all root heights with multiplicity are each at most $H_1=J+4\eta W_1h_0/T$ by the product formula and the root calculation.

For each root $\xi$ use $z=\gamma^{M_1}/\xi\ne0,1$ in $K_0(\xi)$ of degree at most $dT$.
The support of its finite orders gives $\rho(z)\le2h(\xi)$ and $h(z)\le M_1 h_0+h(\xi)$.
The power basis estimate with fractional ideals gives normalized log discriminant at most $1+x+2\mu+\log T+2T h(\xi)$.
Averaging the factorization of $U(\gamma^{M_1})$ in a splitting field gives each summand its own field average.
At $r=\lceil S_0\rceil$ the discriminant contribution from the roots thus costs $O(S_0^{a_*}T H_1)$ in total.
In particular
$$
S_0^{a_*}T H_1
=S_0^{a_*}T J+4S_0^{-6}W_1h_0
\le u^{1-\epsilon/2+o(1)}+8q u S_0^{-6}=o(u).
$$
This controls $H_1$ and $S_0^3H_1$ as well.
The other costs $W_1h_0/S_0$ and $S_0^{a_*}T(2+x+\log T)^{a_*}$ are $o(u)$.
Thus the mean of $\log^-|\tau(U(\gamma^{M_1}))|$ is $o(u)$, including the case of constant $U$.

### Good embeddings and the pair field

For $\bigl|\log|\tau\gamma|\bigr|\le u/(4W_1)$ and $J_\tau\le u/4$ the normalized first row has modulus at most $e^{-u/2}$ by the relation with the second row.
The first mean estimate and $4J/u=o(1)$ show that only a vanishing fraction of embeddings lie in this band.
At most one eighth have absolute log radius above $16h_0$.
Choosing the more frequent sign and inverting point and exponents together if needed gives at least $d/3$ embeddings in the interval $[h_0/(8q),16h_0]$ for the log radius.

The $n_0+1$ alternating intervals of v20 cannot all contain a scaled offset.
A minimal dependence among their chosen vectors would have coefficients bounded by $(2n_0R)^{n_0}$, while successive selected sizes differ by factors exceeding $S_0^9$.
The largest term could not cancel since $\log((n_0+1)(2n_0R)^{n_0})=o(\log S_0)$.
At the resulting $S$ both leading parts are nonzero and have height at most $H_2=J+u/S^{10}$.
For $\lambda=u/(100qS)$ one has $\lambda\to\infty$ and $H_2/\lambda=100qSJ/u+100q/S^9=o(1)$.
Removing the exceptional fractions bounded by $J/\lambda$ and twice $H_2/\lambda$ leaves at least $d/4$ good embeddings.
The tails relative to the retained values are bounded by $\exp(2\lambda-u/(8qS))=e^{-10.5\lambda}$.

Write $\alpha$ for the possibly inverted point, $e$ for the difference of the two row maxima and $z_0=\alpha^e T_B(\alpha)/T_A(\alpha)$ as in v20.
Then $\tau z_0/M=1+O(e^{-10\lambda})$ on the good set.
The bounds on the retained values and log radii give $u/32\le eh_0\le W_1h_0$.
Since $z_0\in\mathbb Q(\alpha)$ the map on conjugates is equivariant and has equal fibers of size $b$.
Their products are units of degree at most $d/b$ and height at most $bh_0$.
For $b\ge d/10$ the product in each fiber has height zero by the strict threshold $\mu_0$ and total measure at most $\mu$.
Equality of the images within a fiber bounds the height of each powered ratio by $4H_2$.
Multiplication over the fiber gives $beh_0\le4bH_2$, impossible since $H_2=o(u)$.

Thus at least $(d/4)(d/4-d/10)>d^2/40$ ordered good pairs have distinct images.
One orbit has good fraction at least $1/40$ and the embeddings of its pair field sample it uniformly.
The ratio $z$ of the two images lies in that field and avoids zero and one.
The mean of $\log^-|1-\sigma z|$ is consequently $\gg\lambda$.
The degree is at most $d^2$ and the normalized log discriminant is at most $2(1+x)+4\mu$ by two power basis bounds.
The two unit powers and four transported values give $h(z)\le 2eh_0+4H_2=O(qu)$ and $\rho(z)\le8H_2$.
With $r=\lceil S^2\rceil$ the upper bound divided by $\lambda$ is
$$
O\left(\frac{q^2}{S}+\frac{q S^7 J}{u}+\frac{q}{S^3}
+\frac{q S^{2a_*+1}(2+x)^{a_*}}{u}\right)=o(1).
$$
Here $q=S_0^{o(1)}$, $S\ge S_0$, $S,x=u^{o(1)}$ and the second term is at most $u^{-\epsilon/2+o(1)}$.
This contradicts the lower bound with no degree cost from the original coefficient field.

### Phase moments for every allowed modulus

The coefficient of $X^j$ in $f$ for $j\ge1$ is the negative of the $j$th moment divided by $M$.
The first $n$ such coefficients and the zero constant suffice because $D$ is integral and $\deg(Df)\le n$.
Distinct nonzero poles give the prescribed coefficients $w_y/M$.
The monicity of $D$ makes the joint finite maxima one and averaging its circle measure gives $W$ since the points are units.
After dividing the whole sum by $1+n/M$, splitting the two radial cases and the signs of both components gives at most eight positive kernels of mass at most one and a constant of modulus at most one.
For each kernel $K$, nonnegative real part gives $\log^+|K|\le\log|1+K|$, with mean of the latter at most $\log 2$ by the root formula applied to numerator and denominator, including boundary singularities.
This proves (9) with only one copy of $\log(1+n/M)$.
In the explicit range all $h(w_\gamma)=0$, so v19 (2) applies with the stated budget on the other simple poles and no dependence on $\epsilon$.

In the other range v18 (4) applies directly to the moments.
Its subsidiary restrictions on $n,H$ enter only in excluding their simultaneous smallness.
For $n>M\log u$ the size logarithm alone suffices.
Under v18 (2) we have $W\le H=O(\log\log\log u)$ and $s\le(\log u)^{1/8}$, giving $s^2(1+W)=o(\log u)$.
The bound $n/M\le\log u$ controls both the size of the parameter vector and the point cost in the rounding step.
The intersection count omits a minimum greater than $\exp(u^{1/3})$ when the torus has dimension at least two, and there are no exceptional intersections in dimension one.
At $Mh(y)\le u^{1/3}$ the rounding saving $u^{2/3}$ dominates the derivative and point costs $u^{1/3+o(1)}$.
The remaining cosets share one exponent set, with total exceptions at most $M u^{-1/4}$ and a common $N\mid M$ satisfying $N\ge M\exp(-u^{3/4})$.
The rotation argument of v17 uses the same exponents on every coset and preserves the full moment ideal.
Its determinant contradiction forces occupancy at least $M^{1/4}$ on every occupied coset.
The $M$th powers of the members of $\Omega$ are distinct, hence so are their $N$th powers.
The $d$ disjoint cosets then force $W\ge M^{1/4}\mu>2M^{1/4}/\log^3(3d)$, incompatible with the assumed smallness since $d\le n\le M\log u$.

Finally $\log\log u\ge(\delta/3)\log x-\log 2$ gives $\log\log\log\log M=\log\log\log u\ge\log\log x-O_\delta(1)$.
This proves (5) with no small-measure threshold or prime factor restriction.
For bounded $\mu$, the orbit contributes exactly $\mu$ to $W$ and the other points contribute at most $A_0(\log x)^{-3/2}$.
Exponentiation and absorption of the additive one give $n\gg M(\log\log d)^{1/8}$ with the claimed dependence.

### Source evidence and limits

I found the local evidence sufficient for the uses above.
The seven directly cited Claim bodies through their final prose newlines match the digests in their selected independent reviews.
I checked the altered arguments in v21 directly.
I used Den09 for the measure convention, Hay59 (1.2) for centered Jensen with the boundary argument, Smy08 and BGH21 for normalization and Mil22 for the finite Galois statements.
The cube approximation, gap estimate and monic discriminant bound have local proofs.
I used the recorded RS17 translate and inclusion checks and the rational relation argument identified through Eve99.
The latter occurs in ND26 U005 and uses no asymmetric estimate.
I accepted polynomial factorization, cyclotomic degrees, the AAS25 degree comparisons, Hen02 Theorem 1.3, the Erd32 interval and Vou96 Corollary 2 at their recorded statement and applicability scopes.
I did not reopen the publications or check the original intersection theory, minimum theorem proof, central binomial estimates, Mann proof or Voutier determinant and numerical verification.

For the two field estimates I accepted Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, p. 6, at the scope of ND26 U001 and R2337.
Taking the height of $1/(z-1)$ and subtracting one finite order at each zero leaves the mean negative part plus a nonnegative finite excess.
The exponent $32^{18}$ on p. 10 applies to the factor multiplying both the log degree power and the normalized log discriminant.
The substitute covering estimate suffices with the sharper attribution on p. 7 still unchecked.
The elementary ranges of bounded parameter or small height and the remaining large-height argument give uniformity over the fields used here.

ND26 U001, Ser26 U001 and R2334 v1 match the digests in R2337 v1.
At Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` the range specialization permits arbitrary degree and the chart width is $27\le32$.
The Witt point and valuation sets precede both tests.
Decay from the first test and the strict weight bound for the elimination coefficients force the first coordinate to have modulus at most one on the second set, where the second family can test the constant one.
I retain the assumptions on the reported build, export fidelity, correspondence to that release and the external checkers and their trusted foundations.
The two Witt declarations are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
I performed no new build, export comparison, kernel replay or independent proof of Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v21 origin](../../claims/Yin_C_G1028_v21.md#origin) | I checked the roles of the comparison, the one-point argument and the separate phase deduction. |
| [Finding](#finding) | [C1028 v21 statement](../../claims/Yin_C_G1028_v21.md#statement) | I checked the truncated mean, other pole budget, alternatives in (2) and uniform conclusion (3). |
| [Finding](#finding) | [C1028 v21 phases](../../claims/Yin_C_G1028_v21.md#phases) | I checked (4), (5), the constants and the bounded-measure consequence for arbitrary phases. |
| [Finding](#finding) | [C1028 v21 moderate](../../claims/Yin_C_G1028_v21.md#moderate) | I checked the contradiction sequence, the derivative saving and the different uses of block vanishing. |
| [Finding](#finding) | [C1028 v21 finite](../../claims/Yin_C_G1028_v21.md#finite) | I checked (7), the local costs and the length estimate for the whole product. |
| [Finding](#finding) | [C1028 v21 large](../../claims/Yin_C_G1028_v21.md#large) | I checked the selected point, descent and both field estimates with the enlarged cost in (8). |
| [Finding](#finding) | [C1028 v21 independent](../../claims/Yin_C_G1028_v21.md#independent) | I checked (9), both modulus ranges, the iterated logarithms and the limits of the application. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, multiplicativity, cancellation and the joint height decomposition (7). |
| [Finding](#finding) | [C904 v286 cut](../../claims/Yin_C_G0904_v286.md#cut) | I checked the gap test over the coefficient field for a unit and a nonzero prefix. |
| [Finding](#finding) | [C1028 v19 statement](../../claims/Yin_C_G1028_v19.md#statement) | I checked the explicit range of (2) for the phase pair and identified the original coefficient cap. |
| [Finding](#finding) | [C1028 v19 comparison](../../claims/Yin_C_G1028_v19.md#comparison) | I checked (5)–(8) including zero evaluations and the single discriminant cost. |
| [Finding](#finding) | [C1028 v19 relation](../../claims/Yin_C_G1028_v19.md#relation) | I checked the common box, rational dependence, degree bound and proper subsum norms. |
| [Finding](#finding) | [C1028 v19 derivative](../../claims/Yin_C_G1028_v19.md#derivative) | I checked nonvanishing after the simultaneous approximation and the derivative content in (11). |
| [Finding](#finding) | [C1028 v19 factors](../../claims/Yin_C_G1028_v19.md#factors) | I checked the radical quotient, excess multiplicity and sparse multiples in each direction. |
| [Finding](#finding) | [C1028 v19 move](../../claims/Yin_C_G1028_v19.md#move) | I checked preservation of short signed differences, the translated relation and the bound on the new span. |
| [Finding](#finding) | [C1028 v19 blocks](../../claims/Yin_C_G1028_v19.md#blocks) | I checked the order induction without the coefficient cost and (15)–(16) at each retained point. |
| [Finding](#finding) | [C1028 v19 loss](../../claims/Yin_C_G1028_v19.md#loss) | I checked (17)–(19), the primitive local divisibility and the sign of the inverse height loss. |
| [Finding](#finding) | [C1028 v19 sum](../../claims/Yin_C_G1028_v19.md#sum) | I checked the subadditivity step and both width terms in (21). |
| [Finding](#finding) | [C1028 v19 scope](../../claims/Yin_C_G1028_v19.md#scope) | I checked the geometric and degree inputs used without the asymmetric alternative. |
| [Finding](#finding) | [C1028 v10 global](../../claims/Yin_C_G1028_v10.md#global) | I matched (8)–(10) with the actual degrees, subsum norms, sparse multiples and modulus raised to a power. |
| [Finding](#finding) | [C1028 v10 approximation](../../claims/Yin_C_G1028_v10.md#approximation) | I checked how the common proper subsum and local removal of nonunit roots enter (10). |
| [Finding](#finding) | [C1028 v20 statement](../../claims/Yin_C_G1028_v20.md#statement) | I checked the measure threshold and the specialization of (1) with order and sign both negative. |
| [Finding](#finding) | [C1028 v20 derivatives](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked inversion, the factorials and the one multiplier cost in (15). |
| [Finding](#finding) | [C1028 v20 descent](../../claims/Yin_C_G1028_v20.md#descent) | I checked the pivot minors, fixed field and the surviving nonzero evaluation. |
| [Finding](#finding) | [C1028 v20 field](../../claims/Yin_C_G1028_v20.md#field) | I checked the mixed selection, costs, span and scales with the replacement for (5). |
| [Finding](#finding) | [C1028 v20 input](../../claims/Yin_C_G1028_v20.md#input) | I checked both bounds in (8) with the absolute exponent and the finite support convention. |
| [Finding](#finding) | [C1028 v20 row](../../claims/Yin_C_G1028_v20.md#row) | I checked the rounding, multiplicity sum and discriminants in the proof of (9). |
| [Finding](#finding) | [C1028 v20 offsets](../../claims/Yin_C_G1028_v20.md#offsets) | I checked both exceptional fractions, the interval selection and the approximation in (11). |
| [Finding](#finding) | [C1028 v20 images](../../claims/Yin_C_G1028_v20.md#images) | I checked the fiber products, transport and the upper and lower bounds on the pair field mean. |
| [Finding](#finding) | [C1028 v7 sources](../../claims/Yin_C_G1028_v7.md#sources) | I checked the evidence limits inherited by the asymmetric estimate. |
| [Finding](#finding) | [C1028 v18 statement](../../claims/Yin_C_G1028_v18.md#statement) | I checked the precise full-orbit and moment hypotheses of (4) for arbitrary modulus. |
| [Finding](#finding) | [C1028 v18 cost](../../claims/Yin_C_G1028_v18.md#cost) | I checked integrality, the identity for joint height and the single scaling in (5). |
| [Finding](#finding) | [C1028 v18 supports](../../claims/Yin_C_G1028_v18.md#supports) | I checked the support and vector sizes used under the subsidiary smallness assumptions. |
| [Finding](#finding) | [C1028 v18 geometry](../../claims/Yin_C_G1028_v18.md#geometry) | I checked the exceptional intersections, simple orders and the savings in the product formula. |
| [Finding](#finding) | [C1028 v18 profiles](../../claims/Yin_C_G1028_v18.md#profiles) | I checked the common exponent set and the parameters passed to the rotation argument. |
| [Finding](#finding) | [C1028 v18 conclusion](../../claims/Yin_C_G1028_v18.md#conclusion) | I checked disjointness for divisors of the modulus and the two size cases. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the row determinant comparison at the actual joint height. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the height of normalized pivot rows for each of the two fixing groups. |
| [Finding](#finding) | [C1028 v9 statement](../../claims/Yin_C_G1028_v9.md#statement) | I checked the hypotheses for both height bounds in (A) on the lifted product. |
| [Finding](#finding) | [C1028 v9 size](../../claims/Yin_C_G1028_v9.md#size) | I checked the radius and width at precision $x^{-10}$. |
| [Finding](#finding) | [C1028 v9 directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the positive integral width and the exclusion of higher rank. |
| [Finding](#finding) | [C955 v1 statement](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) on the support difference lattice of an absolutely irreducible factor. |
| [Finding](#finding) | [C147 v311 vector](../../claims/Yin_C_G0147_v311.md#vector) | I checked the integral replacement preserving short differences in (6). |
| [Finding](#finding) | [C1028 v8 integer](../../claims/Yin_C_G1028_v8.md#integer) | I checked the strict choice of the degree-ten threshold by coefficient finiteness. |
| [Finding](#finding) | [C944 v5 minor](../../claims/Yin_C_G0944_v5.md#minor) | I checked the root height sum for nonintegral coefficients, counting all multiplicities. |
| [Finding](#finding) | [C944 v5 discriminants](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) on the relative power bases, including fractional ideals. |
| [Finding](#finding) | [C901 v624 excess](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) for the archimedean part of the excess. |
| [Finding](#finding) | [C1028 v16 count](../../claims/Yin_C_G1028_v16.md#count) | I checked the omitted successive minimum and the case of a one-dimensional torus. |
| [Finding](#finding) | [C1028 v17 operator](../../claims/Yin_C_G1028_v17.md#operator) | I checked preservation of the moment ideal under the common rotation polynomial. |
| [Finding](#finding) | [C1028 v17 determinant](../../claims/Yin_C_G1028_v17.md#determinant) | I checked the contradiction for its remaining support. |
| [Finding](#finding) | [C1028 v17 occupancy](../../claims/Yin_C_G1028_v17.md#occupancy) | I checked the recurrence bound on every occupied coset. |
| [Finding](#finding) | [C1028 v17 orbit](../../claims/Yin_C_G1028_v17.md#orbit) | I checked the consequence for a full orbit with distinct powers. |
| [Finding](#finding) | [Den09 U001 mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in Section 1. |
| [Finding](#finding) | [Den09 U001 root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and monomial shifts. |
| [Finding](#finding) | [Hay59 U001 hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) with zeros on the circle after removal of zeros at the center. |
| [Finding](#finding) | [Smy08 U001 smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention and absolute height in Sections 1–4. |
| [Finding](#finding) | [BGH21 U001 normalization](../literature/BGH21/Yin_U001.md#normalization) | I matched integer orders and log ideal norms with the local degree convention. |
| [Finding](#finding) | [Smy08 U003 smy08-discriminant-separation](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Vandermonde calculation for the bound in (33). |
| [Finding](#finding) | [Vou96 U001 height](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at the degree of the nontorsion unit in the gap and occupancy arguments. |
| [Finding](#finding) | [Mil22 finite-splitting-field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and conjugate orbit statements for the descent and pair averages. |
| [Finding](#finding) | [RS17 edition](../literature/RS17/readme.md#edition) | I checked the translate comparison and inclusion passages used for the common shifts. |
| [Finding](#finding) | [Hen02 U001 minima](../literature/Hen02/Yin_U001.md#minima) | I checked the specialization of Theorem 1.3 to lattices in their real spans. |
| [Finding](#finding) | [Erd32 U001 erd32-u001](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the interval endpoints in the two directional prime choices. |
| [Finding](#finding) | [AAS25 U002 inputs](../literature/AAS25/Yin_U002.md#inputs) | I checked the torus degree comparison and the degree part of Théorème 4.1 over a common field. |
| [Finding](#finding) | [ND26 U005 nd26-u005-mann](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the rational minimal relation bound through Eve99 for phases. |
| [Finding](#finding) | [ND26 U001 nd26-u001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the normalized statement of Theorem 2.1 and the full field error. |
| [Finding](#finding) | [ND26 U001 approximation](../literature/ND26/Yin_U001.md#approximation) | I checked the scope of the substitute covering estimate on the auxiliary height. |
| [Finding](#finding) | [ND26 U001 witt](../literature/ND26/Yin_U001.md#witt) | I checked the order and purpose of the two Witt tests in Lemma 2.3. |
| [Finding](#finding) | [ND26 U001 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the small and large height ranges and uniformity in the field. |
| [Finding](#finding) | [Ser26 U001 parameters](../literature/Ser26/Yin_U001.md#parameters) | I checked the transcribed degree and discriminant threshold for the two rounds. |
| [Finding](#finding) | [Ser26 U001 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the fixed point and valuation sets, decay and the test of the constant one. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the stated external verification assumptions and the limits of the reference traversal. |
| [Finding](#finding) | [R2334 v1 evidence-for-the-external-theorems](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the extent of the earlier export comparisons and the distinction between intermediate and challenge targets. |
| [Finding](#finding) | [R2337 v1 uniformity-and-evidence-limits](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the scope of the earlier deduction of the uniform estimate from the two-step input. |
| [Finding](#finding) | [R2358 v1 the-two-projections-and-the-field-term-in-4](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I checked the earlier relative discriminant calculation at (5). |
| [Finding](#finding) | [R2861 v1 the-common-box-in-one-variable](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I compared the independent row and minor estimates for the one-variable box. |
