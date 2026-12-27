---
author: Yin
---

# Independent review of the derivative content bound for clustered inverse pairs

## Finding

I found no mathematical gap in (A), its consequence (3), the equivalence of (2) and (7), or the stated sufficient separation condition in the comparable range.
This finding concerns the entire working [C901 v629](../../claims/Yin_C_G0901_v629.md#statement) with SHA-256 `542D117265AFE839688DE93E1D42A3E009185D3B51593C399DE913FF8FCF272B`.
I performed this initial independent review for Sheng Yin (Yin) at `2026-12-27T22:38` UTC as a delegated Codex agent in a fresh isolated context with no role in developing the proof.
I formed my findings from the candidate and the cited mathematical statements and arguments with assessment histories withheld.
Only then did I check the fixed decisions, source evidence and earlier reviews at the interfaces used here.
I used no development dialogue or author defense.

### Powers and scales

The primitive minimum contributes its positive leading coefficient to the multiplicative measure.
Both extreme coefficients have absolute values between $1$ and $\exp(\mu)$, so $\mu<\log 2$ gives a unit and every signed power used subsequently is a unit.
For a minimizing exponent $q$, the automorphisms over $\mathcal A(\alpha^q)$ multiply $\alpha$ by a subgroup of the $q$-th roots of unity of order $l$.
Thus $l\mid q$, $\mathcal A(z)=\mathcal A(\alpha^q)$ and scalar extension gives the lower bound $l$ matching the power equation's upper bound for $[\mathbb Q(\alpha):\mathbb Q(z)]$.
With $e_0=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q]$, the compression gives $d_z=e_0D$ and $\mu=e_0D h(z)$.
The AD07 bound used in C944 v6 forces $D\to\infty$ and gives $e_0\ll(\log D)^4$ and $D h(z)\gg(\log D)^{-4}$.

The integer $u=2G/l$ may be negative or odd.
The equation $\beta^2=z^u$ gives $d\le 2d_z$, minimality gives $d\ge D$, and inversion preserves height, so $h(\beta)=|u|h(z)/2\ge h(z)/2$.
This requires no inclusion of $\beta$ itself in $\mathbb Q(z)$.
For odd $n_i$ the signed differences are even and include all $2n_i$, whose gcd is two.

In C944 v6 (1) the ratio degree is one and the term count is bounded by $2r$ for the given relation.
The signed exponents remain distinct under multiplication by $G$, and primitivity makes the projective height exactly $L$ even with a proper zero subsum.
Thus $\log D\ll L$ and $N\ll LD(\log D)^4$, giving $N/d\ll L^5$ and $\log N\le\log D+O(\log L)$.
Each $p^c$ divides a unit pair's exponent sum or, with one coefficient unit, twice its exponent by (5).
Consequently $\mathcal E\le\log C\ll_r\log N=O(L)$, and a positive lower bound for $\mathcal E/L$ forces $L\asymp\log D$.
In this range a collision in a fixed box gives the indicated bounded orthogonal vector.
With collisions excluded, a dependence gives distinct powers of $\alpha$ with span times height at most $2w\sum_{i<r}|n_i-n_r|h(\beta)=o(\log D)$, contrary to the same fixed term theorem.

### Coefficients and simultaneous truncations

At a root, $\epsilon B/y=-Ay$ uses the full equation even for a partial derivative sum.
This gives (4) without dividing by a possibly vanishing factor.
The ordered off-diagonal monomials remain distinct with $X_r=1$.
For a unit index $i$, replacing $d_j a_j$ by $-d_i a_j$ modulo $p^{c_I}$ gives both congruences in (5).
If $v(d_i)<c_I-e_2$, the diagonal forces another unit $j$, and the other congruences force $b_k\ge c_I-v(d_i)-e_2$ off this pair.
Substitution gives $v(d_k a_k)\ge c_I-e_2$ there.
The same bound for every index follows directly when $v(d_i)\ge c_I-e_2$.
Applying these alternatives first to the full list and then deleting nonunits proves (6).

When $c_I-s_I>e_2$, an exponent at a unit index with valuation greater than $s_I$ would force all products above the minimum.
The two units therefore attain $s_I$, and (5) gives the square difference to depth $c_I-s_I-e_2$.
The two sign differences differ by twice a unit, so the better sign loses at most one more $e_2$.
In the dyadic example the first off-diagonal entry has valuation $t+1$, the other two have at least this valuation, and the half diagonal vanishes modulo $2^t$.
The third product has valuation $t$ and the two sign differences have valuations $1$ and $t-1$.

For each prime the translated columns are independent modulo $p$ by cancellation in the Laurent domain.
A unit minor lifts to every required prime power, giving index $M^{s-k}$ by the Chinese remainder theorem even with different columns at different primes.
The strict pigeonhole inequality also holds at $k=s$.
The resulting nonzero polynomial takes algebraic integer values on tuples of units, and a nonzero value has integer norm whose $p$-valuation sums over all embeddings.
At infinity the mean absolute logarithm of a unit is twice its height, accounting for negative powers and the factor two in the bound.

For fixed $J$ the entire box is independent eventually, so nonvanishing is uniform in the moduli and coefficients.
The upper limit after division by $L$ is bounded by $A_0'(1-k/s)$, which tends to zero as $J$ increases.
Conversely a primitive dependence reduced modulo $2^{\lfloor L\rfloor}$ retains an odd coefficient.
Removing the odd gcd preserves full depth at every embedding, and the clipped sum then equals $\lfloor L\rfloor\log 2$.
This proves the equivalence with the stated quantifiers.

### Prime cuts and the two factorizations

Fix $\eta$ first and hence $\rho,A_0,M_0$ independently of the input.
The dyadic binomial estimate of v618 bounds the weight for $c\le M_0$ and $p<Y$ by $O(M_0Y)$.
For $c>M_0$ and $p^c\le L^{A_0}$ one has $p<L^{1/2}$ and weight at most $A_0\sqrt L\log L$ in total.
Both are $o_\eta(L)$.
The retained ranges include $p=Y$ when $c\le M_0$ and all $c>M_0$ with $p^c>L^{A_0}$.

Of the $r+1$ disjoint open intervals at least one contains no coefficient valuation.
Equality at $b$ omits the term and equality at $b/100$ keeps it.
For each chosen $I$ the tests $B,Q_I/C_I$ and the signed ratios have a unit coefficient and bounded support.
There are boundedly many such tests, and on a discarded pair the clipped value for one of them is at least $\rho c/1000$.
This proves the required weighted loss by (7), including exact zeros.
At retained embeddings (4) yields $v(R)\ge c-b/100$.

In the first case $0\le s_I-k\le b/100$, whence $k\ge c-e_2-11b/100\ge c-b$.
By (4) the reduced derivative has valuation at most $c_I-k+b/100\le12b/100<b/8$.
In the other case all indices outside the two units exceed $b/100$ in valuation and therefore reach $b$.
The sign error has depth at least $b/10-2e_2>b/20$.
Multiplication in (9) gives coefficients $a_i,\sigma a_i$ for the two positive powers and their $\epsilon$ multiples for the negative powers.
Here $p^c\mid n_i+n_j$, the reduced exponent is prime to $p$, and $v(W)\le b/1000\le q/32$.
In both cases the span is at most $2N/p^k$ and the polynomial and its parameters are common to the embeddings at that prime.

### The divided equation and the different

A remaining value of $\Phi$ has valuation at least $31q/32$.
Away from its zeros the logarithmic derivative ratio has valuation at most $-27q/32$.
The integral Laurent exponent contributes no negative valuation, so at least one nonzero root is as close as asserted.
Exact zeros can be assigned directly.
For a common assignment subtraction gives $v(Z^{p^k}-1)\ge27q/32\ge m+2$.
The extraction in v618 works inside $E$ since $2>1/(p-1)$, including at two.
Neither the chosen root nor an extra root of unity has to be adjoined to $E$.

In the localization in (12), $U^{p^m}-1$ is a multiple of $p^{m+2}$ by $m$ binomial steps from $U=1+p^2V$.
The same is true of $U^{-p^m}-1$ by multiplication by a unit.
Since $q\ge m+2$, the two terms containing $f$ reduce to $W(T)W(S)(\Phi(S^{p^k})-\Phi(T^{p^k}))$ at this precision.
The bracket in (12) cancels this expression coefficientwise, so division takes place before applying any derivation modulo the different.

At the selected triple the two arguments of $\Phi$ agree exactly and both values of $f$ vanish.
This kills every term involving a derivative of $W$.
The two logarithmic derivatives of the numerator are $-W_2R(T)+p^kW_1W_2D_2$ and $W_1R(S)-p^kW_1W_2D_2$.
The derivative in $V$ contributes $p^m p^2/U$ times the common logarithmic derivative and $W_1W_2$.
After division, the first two valuations are at least $c-b-m-2\ge c-2b$ and the third is finite with $a_*\le3q/16$.

I checked both inequalities of v626 (5) for arbitrary intersections of the local fields.
Passing to the common unramified base preserves each index and normalized different by unramified base change, the trace-dual bound and the tower formula.
Over this base the uniformizer powers are an integral basis by their distinct valuation classes.
Subtracting the two derivative sums gives the sum of displacements over the complement of the fixing subgroup.
For a maximizing $\sigma$ outside $H_1\cap H_2$ with $\sigma\notin H_1$, every $\sigma h$ for $h\in H_1$ stays outside $H_1$.
Maximality therefore forces the smaller displacement valuation even in a tie.
The resulting coset sum equals the valuation of the difference of the two constant terms because that difference divides every coefficient difference and the evaluation point has positive valuation.
In the expansion at the smaller field's uniformizer, the linear coefficient has summands of distinct valuations modulo one.
The coefficient of order $r'$ loses at most $v_p(r')\le(r'-1)/(p-1)$ relative to it.
This gives the conjugate distance bound, and the tame equality or $1/e_i\le1/p$ gives the second inequality of (5).
The empty complement contributes zero.

For two embeddings satisfying (8) the compositum thus has $\partial_E\le(1-\eta)c+3<c-2b\le\ell$ since $\eta c\ge10b$ and $b>10^4$.
Monic division by $\varphi$ makes the representative derivative well defined modulo $\varphi'(\pi)$.
It kills unramified coefficients and obeys the inverse rule for each unit in the localization.
Differentiating the zero value of $\mathcal H$ gives $v(\dot V)\ge\partial_E-a_*$.
In (11) the $Z$ derivative has valuation at least $\ell$, so $v(\dot\xi)\ge\partial_E-a_*$ as well.

For order $p^j$ with cyclotomic degree at least two, the shifted cyclotomic polynomial evaluated at the representative's constant term has valuation one by Eisenstein.
Its quotient by the uniformizer polynomial after substitution is therefore a unit at $\pi$, giving v618 (4) with $\dot\xi$ unchanged by subtracting one.
Hence $j\le a_*+1$, also directly for the identity and order two at two.
Then $m-j\ge5q/16-2\ge q/4$.
Reduction modulo $p\mathcal O_E$ gives $(Z-1)^{p^{\ell+j}}=0$ in that quotient, enough for (15) even with nilpotents.

### Counting and the smaller exponents

Cauchy–Schwarz over at most $2N/p^k$ groups subtracts exactly $\theta d$ diagonal pairs.
The monic minimum of the unit $\beta$ has distinct roots, and its discriminant counts ordered differences.
All omitted valuations are nonnegative.
Multiplying the pair count by (15) and dividing by $d$ leaves the error $\theta p^{-k+q/4}\le1$.
At infinity the product of the row lengths bounds the Vandermonde determinant, as is also seen by orthogonalizing the rows.
Squaring gives $\log d+2(d-1)h(\beta)$ after taking the logarithm and dividing by $d$.
This is $O(L)$ since $d\le2N$ by the nonzero polynomial $T^Nf(T)$, whose leading coefficient need only be nonzero.
Thus $\theta^2\ll L^5(1+L/\log p)L^{-9}=O(L^{-3})$ uniformly, using $q/4\ge\rho c/80$.
Multiplication by $\sum c_p\log p=O(L)$ gives negligible weight.

For (16) the product of the $J$ successive size ratios is $1/|S_J|\ge(J+1)^{-t}$, including collisions of exponent sums.
The chosen translates thus cost at most $t\log(J+1)\log p/J$ in coefficient height.
For fixed $J,t$ a nonzero auxiliary polynomial has at most $(J+1)^t$ terms.
A monomial cannot vanish, and any vanishing with more terms would have span times height on $\alpha$ at most $4JNh(\beta)/p=O_J(\sqrt{\log L})=o(\log D)$ uniformly for $p\ge Y$.
The fixed threshold of v6 therefore applies simultaneously to all these primes.
Their number is $O(L/\log L)$, making the sum of the $O_{J,t}(1+L/p)$ errors $o_{J,t}(L)$.
The remaining normalized cost tends to zero by taking the upper limit first and then sending $J$ to infinity.

### Taylor coefficient and residue lifts

At odd $p$ a unit index with $\lambda_i=0$ forces (17) by (5) and the off-diagonal coefficient, so $\lambda\ge1$ throughout.
Using the full root equation in the coefficient of order $h_0$ gives the difference of the positive and negative binomial coefficients in (18).
For $p^\lambda\mid N_0$ the terms of orders $1$ through $h_0-1$ in $(1+Z)^{N_0}$ vanish modulo $p^2$ since $v_p(u)\le\lambda-2$ there.
The product in the term of order $h_0$ is congruent to $(-1)^{h_0-1}=1$ modulo $p$, including $h_0=1$.
Multiplication by the integral inverse series therefore gives $N_0/h_0$ modulo $p^2$.

In (17) the chosen pair gives valuation one in an off-diagonal position.
With at least three units, two exponents both opposite to a minimal one modulo $p^{\lambda+1}$ have sum of valuation $\lambda$ since $p$ is odd.
If there is no such off-diagonal position, one unit remains or two units have unequal squares and opposite exponents at that precision.
The diagonal then has valuation one, since nonunit squares vanish modulo $p^2$ and the two-unit expression reduces to $2n_i(a_i^2-a_j^2)/h_0$.
This verifies the content bound without a bound on the size of the Taylor coefficients.
After removing the exact content power at $p$ the support stays in a fixed box.
For this test and $B$, a valuation above $\delta$ costs at most $M_0/\delta$ times the corresponding clipped sum, giving (19).

Outside (17), Frobenius on the residue field gives zero for the reduction of $g_p(\omega)$.
In (17), (7) removes the pairs with first factor valuation at least $1/2$ at cost at most $2M_0$ times the clipped sum.
The product has valuation at least one, so the second factor has positive valuation and the same Frobenius conclusion follows.
The lift lies in the unramified field, hence $v(g_p(\omega))\ge1$.
In both cases the distinct exponents of $g_p$ have moduli at most $2N/p$ and are multiples of $h_0$, with a unit coefficient.
If $h_0a\ge\delta$, the power congruence modulo $p\mathcal O_F$ gives $v((\gamma/\omega)^{h_0}-1)\ge\min(1,h_0a)\ge\delta$.
This persists for negative powers by inversion, forcing $v(g_p(\gamma))\ge\delta$.
The exceptional weight is at most $M_0/\delta$ times (16), proving (20) for any allowed lift.

### Leading coefficients and summation

The leading coefficient of $H$ is $a_i\omega^N$ for the unique $n_i=N$ and can be a nonunit.
For the weighted Gauss valuation one scales the variable by $w_\gamma$ and divides each scaled polynomial by a coefficient of minimum valuation.
The nonzero reductions multiply without cancellation of the whole product.
The substitution in (21) cannot decrease the minimum since the constant term has valuation $a$ and the slope is a unit.
The inverse series of $(1+Z)^N$ is integral, so comparison at order $h_0$ gives $\mathfrak g_a(H)\le1+2\delta<2$.

Since $F=F_0(w_\gamma)$, the monic $P_w$ has degree $e$ and every conjugate has valuation $a$.
Its constant term has valuation $ea$, a positive integer in the unramified base, and the leading term attains the same weighted value.
Monic division by $P_w$ gives an integral quotient regardless of the leading coefficient of $H$.
Thus $ea=1$ and $\mathfrak g_a(H_1)\le2\delta<1$.
Only unit coefficients can attain this minimum, at a unique index because $a>0$.
Evaluation preserves that value and $w_\gamma$ is a uniformizer.
The two derivative expressions therefore give $\partial_F\ge c-3\delta>(1-\eta)c$.

The total weight in (8) is $o_\eta(L)$ for every fixed $\eta$.
On its complement the deficiency is at most $\eta c_p$, and the bound on $\log C/L$ is independent of $\eta$.
Taking the upper limit on the putative failure subsequence before letting $\eta$ decrease proves (A).
At a place with index $e$, residue degree $f_0$ and different exponent $t_0$, the $ef_0$ embeddings contribute $f_0t_0$ in total.
This yields (3) for the field discriminant, with the discriminant of the power basis used only in the pair estimate.

### Source evidence and limits

I found the direct source identifications adequate for the stated uses.
Smy08 supplies the total measure convention and Con26g Theorem 4.8 supplies the norm formula.
Che26c, Hexagon 2612.04014v1, Lemma 2.1 and §6.2 provide the comparisons with successive sumsets and triangular columns.
Chen's triangular change assumes a unit leading coefficient and the determinant estimate assumes full evaluation rank.
The candidate independently proves the modular span count using any unit coefficient and obtains the required nonvanishing separately.
The bounded-center estimate of v626 and the factor result of v628 play contextual roles only.
The attribution questions in R2361 are covered by the cited Sut19 and Dus10 passages in the v618 decision.

I checked the selected proved decisions of v618, v626, C944 v6 and C944 v15.
Their bodies through the last mathematical line with its line ending reproduce the working hashes in R2361, R2383, R2359 and R2389 respectively.
I used these findings to check the scope of earlier evidence.
I accept C944 v6 (1) at fixed term count and ratio degree one with its recorded inputs and source limits.
I checked the application of its compression and both inequalities here and the hypotheses of the estimates it combines.
I did not re-audit the underlying ramification, factor width and plane degree proofs or the original publications.
The Witt input retains the mathematical transcription and reported external verification limits of Ser26.
I did not repeat a formal build or kernel check.

The bound permits exceptional primes and embeddings and assumes the clustered relation and independence at the required scale.
This review establishes no general construction of that relation, gives no geometric derivative estimate and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0901_v629.md#origin) | I separated the two earlier comparisons and Chen’s methods from the inputs used to prove (A). |
| [Finding](#finding) | [C901 v629](../../claims/Yin_C_G0901_v629.md#statement) | I checked the quantifiers, signs, gcd conditions, power allowance, both independence formulations and the weighted conclusions. |
| [Finding](#finding) | [Partial sums](../../claims/Yin_C_G0901_v629.md#coefficients) | I checked (4)–(6), the unit count, the two sign losses and the dyadic example. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0901_v629.md#scale) | I checked the degree and height bounds, the failure subsequence and the sufficient separation condition. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0901_v629.md#translations) | I checked independence modulo each prime, the index, the strict pigeonhole bound and both norm estimates. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_G0901_v629.md#boxes) | I checked uniformity in all local tests and the primitive reduction proving the converse. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0901_v629.md#ranges) | I checked both discarded prime ranges, endpoint conventions and conversion of clipped sums to weights. |
| [Finding](#finding) | [Factorizations](../../claims/Yin_C_G0901_v629.md#factor) | I checked the valuation gap, both choices in (9), their spans and every derivative bound in (10). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0901_v629.md#groups) | I checked the nearby root argument, the number of groups and extraction in the actual compositum. |
| [Finding](#finding) | [Divided equation](../../claims/Yin_C_G0901_v629.md#equation) | I checked integrality, exact vanishing and the three differentiated expressions with their losses. |
| [Finding](#finding) | [Compositum](../../claims/Yin_C_G0901_v629.md#different) | I checked the different bound, both derivative congruences, the exceptional torsion orders and (15). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0901_v629.md#count) | I checked the diagonal correction, ordered differences, determinant estimate and uniform decay of the fraction. |
| [Finding](#finding) | [Smaller exponents](../../claims/Yin_C_G0901_v629.md#reduced) | I checked auxiliary support growth, simultaneous nonvanishing, prime counts and the order of limits in (16). |
| [Finding](#finding) | [Taylor test](../../claims/Yin_C_G0901_v629.md#taylor) | I checked the choice of order, inverse powers, the off-diagonal and diagonal cases and (19). |
| [Finding](#finding) | [Residue lift](../../claims/Yin_C_G0901_v629.md#residue) | I checked both reduced tests, the unramified lift and the weighted exceptional set for (20). |
| [Finding](#finding) | [Local factor](../../claims/Yin_C_G0901_v629.md#gauss) | I checked translation at the chosen radius, the leading coefficient, monic division, unique minimum and derivative identity. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0901_v629.md#total) | I checked the limit in the deficiency estimate and the normalized field discriminant formula. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v629.md#limits) | I checked where fixed term count, comparable scales and the hypotheses on the clustered relation enter. |
| [Finding](#finding) | [C901 v626 context](../../claims/Yin_C_G0901_v626.md#statement) | I verified the fixed bound on the number of centers in the comparison. |
| [Finding](#finding) | [C901 v628 context](../../claims/Yin_C_G0901_v628.md#statement) | I checked the scope of the separate two-direction factor statement. |
| [Finding](#finding) | [C944 v6 bounds](../../claims/Yin_C_G0944_v6.md#statement) | I matched (1) to the original signed relation, the separated box and the auxiliary polynomials in (16). |
| [Finding](#finding) | [C944 v6 powers](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing degree, unit tail and height lower bound for the use with twice the signed power. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the unramified subfield, trace dual, power basis and derivative congruence in both local arguments. |
| [Finding](#finding) | [C901 v618 torsion](../../claims/Yin_C_G0901_v618.md#derivative) | I checked (4) for the representative of the shifted root of unity and the excluded linear case. |
| [Finding](#finding) | [C901 v618 extraction](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the contraction at final depth two for every prime. |
| [Finding](#finding) | [C901 v618 prime powers](../../claims/Yin_C_G0901_v618.md#sum) | I checked the dyadic factorial argument and the embedding normalization. |
| [Finding](#finding) | [C901 v626 fields](../../claims/Yin_C_G0901_v626.md#fields) | I checked (5) with rationally normalized valuations and the displacement sums over the common unramified base. |
| [Finding](#finding) | [C901 v626 coset](../../claims/Yin_C_G0901_v626.md#coset) | I checked (6) including ties and the constant term of the relative polynomial. |
| [Finding](#finding) | [C901 v626 distance](../../claims/Yin_C_G0901_v626.md#distance) | I checked the conjugate distance estimate and the tame and wild losses in (5). |
| [Finding](#finding) | [C901 v626 average](../../claims/Yin_C_G0901_v626.md#average) | I checked the local degree count used to pass from embeddings to the norm of the different. |
| [Finding](#finding) | [C944 v15 extensions](../../claims/Yin_C_G0944_v15.md#valuation) | I checked that conjugation over the complete unramified base preserves the valuation of the chosen parameter. |
| [Finding](#finding) | [C944 v15 Gauss valuation](../../claims/Yin_C_G0944_v15.md#gauss) | I checked multiplicativity after scaling the variable in the local field. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient and the finite and infinite weights in the height convention. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Definition 4.1 and Theorem 4.8 on the trace dual and the absolute discriminant norm. |
| [Finding](#finding) | [Che26c U001 sumsets](../literature/Che26c/Yin_U001.md#growth) | I checked the comparison with Lemma 2.1 on page 4 and the independent counting argument here. |
| [Finding](#finding) | [Che26c U001 columns](../literature/Che26c/Yin_U001.md#columns) | I checked the leading coefficient and rank hypotheses in §6.2 on pages 14–15 for attribution. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked the cyclic power calculation in (3) and equality of the abelian intersections. |
| [Finding](#finding) | [AD07 U001](../literature/AD07/Yin_U001.md#rational-base) | I matched the abelian field and the relative degree to the bound with an absolute constant. |
| [Finding](#finding) | [C944 v6 angular estimate](../../claims/Yin_C_G0944_v6.md#relative) | I checked the fixed number of differences in the relative discriminant average. |
| [Finding](#finding) | [C944 v6 dependence](../../claims/Yin_C_G0944_v6.md#dependence) | I checked the minimal relation, simplicity and degree after dividing the exponents by their gcd. |
| [Finding](#finding) | [C944 v6 widths](../../claims/Yin_C_G0944_v6.md#plane) | I checked the field retained at the two widths and the hypotheses used for the plane. |
| [Finding](#finding) | [C944 v6 coefficients](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the product formula for successive gaps and restriction to a minimal vanishing sublist. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#statement) | I checked the hypotheses for relative ramification at the primitive width in v6. |
| [Finding](#finding) | [C944 v4](../../claims/Yin_C_G0944_v4.md#statement) | I checked the width comparison used for a factor through the chosen point. |
| [Finding](#finding) | [C944 v4 coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I checked the exclusion of rank one by the relative power degrees. |
| [Finding](#finding) | [C944 v4 plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked the size and coefficient conditions at the original width. |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) | I checked the varying-field degree estimate applied to the squarefree minimum in v6. |
| [Finding](#finding) | [ND26 U003 index](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the direction of (4.4) for the integral minimum in v6. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree factor on both logarithms in the discriminant identity. |
| [Finding](#finding) | [ND26 limits](../literature/ND26/readme.md#independent) | I checked the stated limits of the source inspections behind the width bound. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the transcription and external verification limits inherited through v6. |
| [Finding](#finding) | [C345 v965 local fields](../../claims/Yin_C_G0345_v965.md#local) | I checked the degree formula by reduction of the lattice of integers. |
| [Finding](#finding) | [C345 v965 different](../../claims/Yin_C_G0345_v965.md#dual) | I checked interpolation and the tower formula with valuations divided by the logarithm of the prime. |
| [Finding](#finding) | [C901 v623 trace dual](../../claims/Yin_C_G0901_v623.md#local) | I checked the trace reconstruction for intersecting fields in the unramified base change of v626. |
| [Finding](#finding) | [C901 v623 embeddings](../../claims/Yin_C_G0901_v623.md#total) | I checked the contribution of the local degree in the norm formula reused by v626. |
| [Finding](#finding) | [ND26 U002 local fields](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the cited Stacks passages as recorded for Hensel lifting, unramified base change and local degrees. |
| [Finding](#finding) | [ND26 U002 trace convention](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace-dual convention using the recorded Conrad evidence. |
| [Finding](#finding) | [Sut19](../literature/Sut19/readme.md#power-basis) | I checked the attribution of the monogenic formula to Proposition 12.23 on page 9. |
| [Finding](#finding) | [Dus10](../literature/Dus10/readme.md#prime-powers) | I checked the attribution of the prime-power bound to the two estimates on page 4. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I checked the reviewed v618 body, the local identities covered and the two attribution questions. |
| [Finding](#finding) | [R2383](Yin_R_G2383_v1.md#finding) | I checked the reviewed v626 body and coverage of the compositum argument and embedding weights. |
| [Finding](#finding) | [R2359](Yin_R_G2359_v1.md#finding) | I checked the reviewed v6 body and the boundaries of its reliance on the three earlier estimates. |
| [Finding](#finding) | [R2389](Yin_R_G2389_v1.md#finding) | I checked the reviewed v15 body and the scope of its extension and Gauss valuation checks. |
