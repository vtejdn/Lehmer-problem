---
author: Yin
---

# Independent review of the two obstructions for phase moments in C1028 v16

## Finding

At 2027-01-01T14:14 UTC I found **no mathematical gap in (2) or (3)** under the hypotheses of [C1028 v16](../../claims/Yin_C_G1028_v16.md#statement).
I also verified the example concerning separate subtraction of cosets.
The input was the entire working file at SHA-256 `BED6CF6F35646CE5DA622993DDBD2C76DD0520092CEE0114C2120470883C70B4`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed input, the mathematical questions, the objective and the main agent's startup facts.
I formed my first findings from the candidate and the relevant mathematical sections of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence and earlier review coverage.
I received no proposer discussion or defense.
This finding covers the intermediate argument and gives no Task verdict.

### Strict records, congruences and height

The coefficient bound $2\binom ji$ at measure at most $\log 2$ gives attainment and forces $d\to\infty$.
Below $\log 2$ a zero root could be deleted and a proper factorization would have a positive measure factor of smaller degree, both contradicting strict decrease.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, so the roots are units.
Irreducibility and positive measure exclude torsion.
If $F_0=\mathbb Q(\alpha^b)$ is a proper subfield of $K_0=\mathbb Q(\alpha)$ for $b\ge1$, the extensions of any embedding of $F_0$ give the same modulus for $\alpha$.
Applying $\log^+$ to the modulus of the relative norm thus counts the sum of the positive logarithmic parts of all the extensions.
For $\gamma=N_{K_0/F_0}\alpha$ this gives $[F_0:\mathbb Q(\gamma)]m(P_\gamma)=\mu$, a forbidden smaller degree with positive measure at most $\mu$.
Consequently every positive power has degree $d$ and separates all $d$ conjugates, even for an exponent depending on the input.
Each original height is $\mu/d$ with the leading coefficient included in the general root formula.

The monic polynomial on $x^{-1}$ has integral coefficients and unit constant term.
Its recurrence propagates the given block of $n$ moments in both directions modulo the full ideal $M\mathcal O_K$.
Expansion at zero gives coefficients $-s_j/M$ for $j>0$, so multiplication by $G$ gives integral $F$ through its full degree at most $n$.
At $X=x(1+t)$ the summand with this pole has principal term $w_x/(Mt)$, which ensures a nonzero pair and simple poles exactly at $E$.
The monic denominator gives finite joint maximum one.
Factoring $G$ out of the archimedean maximum and averaging its root sum gives exactly $W$ plus the mean integral of $\log^+|f^\sigma|$.
The integer valuations with weight $\log N\mathfrak p$ count ramification in the order and residue degree in the norm.
The products of the relative ramification indices and residue degrees sum to the extension degree, which is also the number of extensions of each complex embedding.

At every embedding all weights have modulus one.
The two pole lists give $1/(1-x\bar z)$ and $1-1/(1-z/x)$ on the circle.
Splitting real and imaginary parts by sign gives at most eight kernel sums with nonnegative coefficients and one constant, each with mass or modulus at most $n/M$.
For each sum $\mathcal K$ the real part is nonnegative, so $|1+\mathcal K|$ dominates both one and $|\mathcal K|$.
After clearing its denominators the numerator and denominator of $1+\mathcal K$ are zero free in the open disk.
Centered Jensen applied separately gives mean $\log(1+\mathcal K(0))$, with integrable boundary singularities.
The triangle inequality costs at most $\log 9$ in addition to the nine bounds $\log(1+n/M)$.
This establishes (4) for complex weights without a symmetry assumption.

### The common support and its cost

I checked the one-variable argument at the actual joint height $H$.
Poisson majorization gives two divided functions whose Taylor coefficient lists each have squared norm at most one at every embedding, including circle zeros by the integrable linear factor calculation.
Averaging yields one mass of total at most two.
For the shift construction the Gaussian overlap is the normalized mass of a fiber of $g\cdot(u-v)$.
Pairing the sum and difference modulo twice the lattice and applying Cauchy–Schwarz gives the translate inequality.
Summing over cosets gives monotonicity even for different ranks by absolute convergence, with perpendicular shifts accounted for by the parallelogram identity.
Rotating two copies into the product of the lattices scaled by $1/\sqrt2$ gives $A_{\sqrt2 s}(y)^2\ge A_s(y)$ in the notation of C147 v310.

At most $\lceil2/\tau\rceil$ additions are possible and the distance between translates gives overlap at least $3/4$ on the mass removed with each addition.
The extra removal at the end of each stage uses the weaker threshold $1/2$, which suffices for the decay estimate.
Eight variance doublings give the power $256$ between successive stages.
The weighted sum of batch masses at the selected stage is at most $3\tau$ by summing the geometric weights.
The earlier batches cost $O(\tau)$ by the decay $16^{-(j-i)}$ of their integrated loss.
For the later batches closeness forces indices differing by at most one, since an earlier point two stages back already has overlap at least $2^{-1/256}$ at the preceding stage of the later point.
The neighbor bound then gives $4\tau v$ in the square of the remaining mass $v$.
The other ordered pairs cost $O(\tau^2)$ after integration since $\sum_{a\ge1}4^a(15/16)^{256^{a-1}}$ converges, including the final residual batch.
Bounding $(v-4\tau)_+$ by the other pair contribution divided by $4\tau$ and cutting off a Gaussian tail of mass at most $\tau/4$ preserves the integrated $O(\tau)$ bound and a positive mean cardinality.
This gives a nonempty translated set and the exterior sum estimate for every retained row set of size at most twice its cardinality.

For $\tau=c e^{-4H}$ the set of $s$ shifts has $k,\log(2R_*)\ll e^{4H}$ and $\log(2s)\ll e^{8H}$.
Selecting the first independent rows before division scales each rank $p$ minor on those rows by $e^{-pL_\sigma}$ after embedding, since all earlier rows lie in the preceding retained span.
The finite determinant estimate and product formula give mean log modulus at least $-pH$ for a nonzero divided minor.
At full rank $2s$ at least $s$ rows lie outside the shifts.
The exterior sum and concavity give an upper bound $-2sH+(s/2)\log(2Cc)$ for an absolute $C$, a contradiction for $2Cc<1$.
Signed maximal minors now give a relation over the given field with both rows nonzero and joint coefficient height at most $pH\le2sH$ by the divided column norms and finite estimates.

In the identity $U_*G=V_*F$ a gap greater than $n$ separates the contributions on both sides.
Any occupied block presents the quotient, and discarding the other coefficients decreases or preserves every local maximum.
Subtracting the minimum exponent and its chosen lift gives weights in $[0,sn]$ and vectors in the doubled box.
The rank is positive because the quotient has poles.
Reducing free coordinates modulo the absolute pivot determinant preserves integrality of the pivot solution by the adjugate formula.
The determinant and cofactors are bounded by $(kR)^k$, giving (6) without changing the distinct weights.
Indeed $A\le\log\log u+O_{c_0}(1)$ makes $k\log(2kR)+\log(2s)+\log(2+J)=o(\log u)$ by (4).
All these costs are uniform in the field and the auxiliary choices.

### Counting on the subtorus that contains the curve

The saturated prefix $J_r$ is a direct summand, so the coordinate ring of $T$ is the Laurent ring of the free abelian group $\mathbb Z^k/J_r$ over $\overline{\mathbb Q}$.
Polynomial unique factorization over a field persists after inverting the variables.
The parametrization by the primitive vector $v/g$ identifies the connected curve cut out by $\Lambda$ and $y\mapsto y^g$ gives exactly $g$ parameters per point.
The remaining $b_i$ together with $J_r$ generate a subgroup of finite index in $\Lambda$, so their common locus in $T$ is a finite disjoint union of translates of this curve.
Appending a vector pairing to one with $v/g$ to a basis of $\Lambda$ gives determinant of absolute value one and perpendicular distance $g/\|v\|_2$.
Thus $\operatorname{covol}(\Lambda)=\|v\|_2/g$.
The Euclidean ball in its span contains the cube of side $2/\sqrt{k-1}$ for $k>1$, proving (7) from Minkowski's upper product bound.
For $k=1$ the empty product equals $\|v\|_2/g=1$.

Saturation can only lower the prefix covolume, so the projective degree comparison gives $\deg T\le 2^{k/2}\prod_{i\le r}\lambda_i$, also valid for $r=0$.
I used geometric factors on this $T$ throughout.
A monomial shift of each original row or its derivatives gives degree at most $D=2kR$.
The divisor degrees sum to at most $D\deg T$ by the projective intersection bound over a common field of definition of all components.
Decomposing a reducible equation costs at most its degree and components off the open torus can be dropped.
If $k-r=1$, nonvanishing on the point divisor gives zero common points.
Otherwise an auxiliary equation nonzero modulo $Q$ leaves dimension at most $k-r-2$ at cost at most $D\deg Q$.

At each subsequent cut a contained component keeps its degree and a proper cut costs at most $\sqrt k\lambda_i$ while lowering dimension.
Induction on the remaining equations bounds the sum from a component of dimension $t$ by its degree times the largest product of at most $t$ remaining costs.
A proper cut of a point contributes nothing.
Any positive-dimensional final component meeting the parametrized curve would contain it, impossible since $Q(y^v)$ is a nonzero Laurent polynomial.
Counting the isolated intersections with up to four equations per divisor therefore costs at most
\[
 4gD^2\deg T\prod_{i=r+2}^{k-1}\sqrt{k}\lambda_i
 \le 4D^2 2^{k/2} k^k\|v\|_2/\lambda_{r+1}.
\]
Here the preimage factor cancels the denominator $g$ from (7), and the omitted minimum exceeds $B$.
Equations (5) and (6) absorb all growing factors into $M u^{o(1)}$ before division by $B$, giving the stated $Z$.

### Cancellation and rounding of the derivative

A direction annihilating $J_r$ acts on characters independently of the representative.
Coordinate widths add under multiplication because the extreme coefficient products are nonzero.
Thus $Q\mid\partial_{d'}Q$ with nonzero derivative implies a monomial quotient whose translation preserves the finite support, hence a scalar.
Including the zero derivative gives exactly constant pairing on the support.
A factor with a nonzero specialized root cannot have constant $v$ pairing since its specialization is nonzero.
Each actual pole has a contributing factor with $l>j$ by summing specialized multiplicities with signs.
The distinct weights of the terms of $V(X^v)$ give an invertible Vandermonde system on their values at any nonzero parameter, so $l<s$.
The solutions obtained from the free columns for the short relation matrix span $J_r^\perp$ with entries bounded by $B^r$ by the row determinant bound.
For $r=0$ one uses the coordinate vectors.
Since $v$ belongs to the span, one choice $c$ per divisor has $\partial_c Q$ nonzero modulo $Q$.

Modulo $Q$, exactly one derivative must land on each copy in $Q^l$ at order $l$.
The first three tests therefore exclude multiple specialized zeros and zeros of either residual factor, also when $j=0$.
Outside those tests the pole order is $l-j$, hence $l=j+1$.
At $y^v$ the residue in the coordinate $X=y(1+t)$ is $U_0/((\partial_vQ)V_0)=w_y/M$.
The mixed derivative of $V$ contributes $l!(\partial_vQ)(\partial_cQ)^{l-1}V_0$ and the derivative of $U$ contributes $(l-1)!(\partial_cQ)^{l-1}U_0$.
Their ratio is $Ml/w_y$, including $l=1$.

The cube argument gives a single $q,m$ with $\log q\le k\log\lceil e^{u^\theta}\rceil=u^{\theta+o(1)}$ and error at most $e^{-u^\theta}$.
The integer pairings $m\cdot b_i$ for $i\le r$ have modulus at most $\sqrt{k}B e^{-u^\theta}<1$ eventually.
Thus $m$ and $b=qv-Mm$ annihilate the saturated prefix as required.
Linearity and (9) give the two expressions in (10) with the minus sign.
At finite primes the first uses integral multipliers and unit values, so the joint coefficient maximum bounds $|Z_y|_{\mathfrak p}$.
At infinity the second gives the factor $kR e^{-u^\theta}$ and at most $s$ terms of weights between zero and $sn$.
At a point satisfying $Mh(y)\le u^\eta$, a nonzero $Z_y$ would give by the product formula
\[
 0\le -u^\theta+J+O(sk\log(2kBR))+sn h(y)
 \le -u^\theta+u^{\theta/2+o(1)}+u^{\eta+o(1)}<0
\]
eventually, using $sn h(y)\le s A u^\eta$ and fixed $0<\eta<\theta<1$.
This calculation uses coefficients of the original rows and incurs no height cost for the factors of their restrictions.

It follows that $\partial_b Q$ vanishes at the point since the other mixed derivative factors are nonzero.
When $Q\nmid\partial_b Q$, the fourth test $\partial_b^l V$ vanishes there and is nonzero modulo $Q$.
It stays in the same box and is fixed per divisor, so the count applies to all four tests together.
For the remaining divisors every support difference has $q(v\cdot e)=M(m\cdot e)$, giving full $\boldsymbol\mu_{L_0}$ cosets even if some specialized terms cancel.
The first three tests alone control $S\setminus E$ for all heights.
The fourth controls the points of low height in $E\setminus S$, with at most $MW/u^\eta$ further points by summing heights.
This verifies both inclusions and both size bounds in (11).

### The size obstruction

On a subsequence violating (2), $\eta=1-\epsilon$ includes every original root, even at equality.
Choose any fixed $\theta$ strictly between $\eta$ and one.
Voutier's Corollary 2 applies to a nonzero root of infinite order and degree $d\ge2$, giving $\mu=d h(\alpha)>2/\log^3(3d)$.
Together with $M\ge c_0d$ this gives $M/d\ll u^4$, so $Z=o(d)$ and $\log d=u+O(\log u)$.
There are at most $(A+1)q=o(d)$ surviving cosets, each containing at most one original root by degree preservation.
This contradicts $|\Omega\setminus S|\le Z$ and proves (2), including its consequence for $M\le Cd$.

### Sparse values in roots of unity

I checked (12) with arbitrary complex coefficients and without an order bound on the phases.
Any finite relation over $K'$ uses a finite coefficient conductor coprime to $L$.
For a prime $p\mid L$ occurring in the terms, adjoining all other prime parts still gives a conductor coprime to $p$.
The cyclotomic degree formula and multiplicativity give relative degree $\varphi(p^e)$ for a primitive root of the largest required $p$-power order.
Grouping the terms by this part gives a polynomial of degree below $p^e$ at a primitive root.
Any nonzero multiple of $\Phi_{p^e}$ in this range repeats its multiplier in $p$ disjoint blocks of length $p^{e-1}$.
Fewer than $p_0$ terms therefore force each grouped coefficient to vanish.
Iteration over the primes proves the asserted independence even for prime powers exceeding the ones in $L$.

After collecting exponents modulo $L$, a nonzero character sum vanishing on a nonempty index set gives dependent columns on that set.
For a minimal dependence of size $h$ the rank is $h-1$, and the signed minors from $h-1$ fixed independent rows give a relation on every row of the set.
Each minor is nonzero by minimality.
There are at most $h!\le D_1$ expanded terms in total.
After collecting equal powers within a column at least one term survives there.
For distinct columns each coincidence has at most $\gcd(i-j,L)\le L/p_0$ solutions.
Outside at most $D_1^2L/p_0$ indices independence excludes the relation.
This proves the zero bound without imposing an arithmetic condition on the original coefficients.

On $I$ each list separately is independent by that bound, so a minimal dependence of the combined list uses both sides.
The same minors now contain products of fixed phase values from the chosen rows.
After grouping equal constant $\mathcal P$-parts within columns, the complementary factors and signs give coefficients in $K'$.
Outside the same collision bound, independence matches any fixed surviving left term to exactly one right term and equates their complementary coefficients after including $\xi(t)$.
One match occurs at least $(L/2-D_1^2L/p_0)/D_1\ge L/(4D_1)$ times.
The coefficient ratio is a root of unity because it equals the complementary part at an attained index.
The equality of the other parts then gives a single $\omega\zeta^{a_1t}$ on this subset.
Since $p_0>8D_1^3$, its size exceeds the zero bound for the original difference of at most $2s$ characters.
The resulting equality holds on the entire grid and specifies weights wherever the denominator is nonzero.

### Removal and the prime divisor obstruction

Under (3) set $\theta=2\epsilon/3$ and $\eta=\epsilon/2$.
Then $q<\exp(u^\epsilon)$ eventually, so $(q,L)=1$ and $L\mid L_0$.
The estimates $Z/L\le u^{\epsilon/3}\exp(-u^{\epsilon/3}/2)$ and $MW/(Lu^\eta)\le H_0u^{-\epsilon/6}$ give (14).
Also $\log(8D_1^3)=O(s\log(2s))=u^{o(1)}$, which verifies the strict threshold for (12).
For each coset of $\boldsymbol\mu_L$ in $S$, a factor supplying one point supplies the whole coset because $L\mid L_0$, so the same $l,c$ work throughout.
At least $L-Z$ positions give unit poles and nonzero denominators in (9).
Choosing one as $\beta$ gives the quotient in the stated orientation $Ml\partial_c^{l-1}U/(\partial_v\partial_c^{l-1}V)$, with at most $s$ terms per row after substitution.
Equation (12) supplies one character times a root of unity on all good positions.

Subtracting on every position, including holes, removes $L\omega\beta^{-j}$ for $j\equiv a_1\bmod L$ and zero otherwise by finite summation.
This works for all integer indices after a finite extension of the number field and leaves divisibility by $L$.
On $S$ only points of $\mathcal X$ can remain, so $r'\le |E\setminus S|+Z=o(L)$.
All remaining points are units and their nonzero weights are algebraic integers bounded by two at every embedding.
Height is constant within each disjoint coset and at least $L-Z$ positions were counted in $W$.
Thus the total remaining height is at most $W+LW/(L-Z)$.
Each original root in $S$ costs at least $(L-Z)\mu/d$ in a different coset.
Since $(L-Z)\mu\gg e^u/u^{3+\epsilon/3}\to\infty$, the proportion covered tends to zero.
Untouched original roots have weight one and ensure $r'>0$, even if $S$ is empty.

The indices $0,-1,\ldots,1-r'$ test all powers through degree $r'-1$.
Testing $D_0(X)/(X-x)$ isolates $z_xD_0'(x)\in L\mathcal O_K$.
The product is nonzero and the norm gives mean log modulus at least $r'\log L$.
The derivative product is the squared Vandermonde up to sign, and each power row has norm at most $\sqrt{r'}\max(1,|\sigma x|)^{r'-1}$.
Orthogonal projection and the bound on the weights give an upper bound $r'\log(2r')+2(r'-1)\sum_{x\in E'}h(x)$ including $r'=1$.
Consequently $\log(L/r')=O(1)$, contradicting $r'=o(L)$.
This proves the exclusion in (3) independently of a size ceiling on $M$.
For prime $M$ take $a=1$ since $u>u^\epsilon$ eventually.

### Examples and evidence limits

In the three-point comparison the first two moments are zero and three, so the second divided by its index is nonintegral.
For the example in v16 summing first on the fibers gives zero unless $j=r_0 k$.
For $k$ congruent to $0,1,2,3$ modulo four I get respectively $2r_0(1+i),-2ir_0,0,2r_0$.
The coset $\boldsymbol\mu_{2r_0}$ contributes $r_0(1+i)$ at $4r_0$, and $(1+i)/2$ has norm $1/2$ in $\mathbb Q(i)$, excluding integrality in every extension.
The other coset also fails separately by subtraction.
The two coefficients $(1+i)/2$ and $(1-i)/2$ multiply distinct characters even at $r_0=1$.
This tests separate subtraction only, since all $2M$ points are torsion.

I found the source evidence sufficient at the indicated interfaces.
The mathematical bodies through the last prose newline of C904 v309, C904 v284, C147 v310 and C934 v13 match the digests in R2861, R2221, R2554 and R1951 respectively.
I used the recorded edition and passage checks for the external statements and checked their applicability here.
I did not independently audit the original sources, the intersection theory behind the degree bounds or Voutier's proof and numerical verification.
The asymmetric estimate and its Witt inputs play no role in this argument.
The result leaves the case of general composite moduli outside the two obstructions open and supplies no construction on shrinking records or unrestricted Mahler measure conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1028_v16.md#origin) | I distinguished the phase problem and its motivating comparisons from proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v16.md#statement) | I checked (1)–(3), both uniform tail quantifiers, total measure, the two consequences and the height budget. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1028_v16.md#circle) | I checked moment propagation, integrality, residues, embedding averages and (4). |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G1028_v16.md#box) | I checked the common support, block separation, integral lift and the growth in (5)–(6). |
| [Finding](#finding) | [Subtorus](../../claims/Yin_C_G1028_v16.md#torus) | I checked saturation, the parameter fibers, covolumes and (7). |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G1028_v16.md#count) | I checked (8) on the actual torus, including containment, isolated points and growing dimension. |
| [Finding](#finding) | [Pole orders](../../claims/Yin_C_G1028_v16.md#orders) | I checked the three tests, the bounded direction and the mixed factorials in (9). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G1028_v16.md#round) | I checked descent of both directions, the two local estimates in (10) and the fourth test. |
| [Finding](#finding) | [Surviving cosets](../../claims/Yin_C_G1028_v16.md#cosets) | I checked both exceptional sets in (11) and the contradiction proving (2). |
| [Finding](#finding) | [Phase values](../../claims/Yin_C_G1028_v16.md#phases) | I checked independence, both minor arguments, matching in (13) and extension to (12). |
| [Finding](#finding) | [Subtraction](../../claims/Yin_C_G1028_v16.md#remove) | I checked (14)–(15), missing positions, all moments and survival of original roots. |
| [Finding](#finding) | [Residual moments](../../claims/Yin_C_G1028_v16.md#determinant) | I checked interpolation, the nonzero norm, the squared determinant and the contradiction proving the exclusion. |
| [Finding](#finding) | [Two cosets](../../claims/Yin_C_G1028_v16.md#limits) | I checked all residue classes, separate nonintegrality, the two characters and the scope of the example. |
| [Finding](#finding) | [C1028 v14](../../claims/Yin_C_G1028_v14.md#limits) | I recomputed the three-phase example used for motivation. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#statement) | I checked the earlier modulus hypotheses for context only. |
| [Finding](#finding) | [C1028 v12 scope](../../claims/Yin_C_G1028_v12.md#limits) | I distinguished the earlier asymmetric estimate and its Witt inputs from the present proof. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficient and zeros at zero. |
| [Finding](#finding) | [Den09 height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the disputed normalization is avoided. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and the boundary argument in Part I, §1.2, pp. 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and degree divisor in v2, §§1–4. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), finiteness, algebraic units and norm descent for arbitrary positive powers. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime ideal orders and absolute norms in v5, §2, p. 4. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, extension invariance and (7) for the integral pair. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree and norm weights in (16). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the projective normalization in (1). |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#moments) | I checked the coefficient relation (8) and the two unit endpoints for inverse nodes. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the two kernel identities and the disk argument adapted to phases. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and minor bounds at the actual height over the given field. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both inequalities (4)–(5). |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#translates) | I checked the signed relation on all rows and its coefficient height. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked Poisson majorization and the Taylor square sums for the complex adaptation. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for mass at most two and every required row set. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked inclusion of lattices, extension of the list and the change of scale. |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked removal, termination and selection of the stage in (4)–(6). |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the ordered pairs, both ends of the stage range and the integrated bound (7). |
| [Finding](#finding) | [C147 v310 cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the Gaussian tail, averaging and translation for the finite radius. |
| [Finding](#finding) | [C345 v924](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity and the translate inequality at width one. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked the v3 evidence for Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the binding and coverage of the common box calculation only. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the coverage of the initial rows and signed minors. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the Gaussian shift lemma and its source comparison. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#proof) | I checked the use of polynomial unique factorization before Laurent localization. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | I checked the passage evidence for Hun74, III.6.11–14, pp. 162–164. |
| [Finding](#finding) | [C147 v287](../../claims/Yin_C_G0147_v287.md#flag) | I checked the upper degree estimate in (2) for the saturated prefix. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#inputs) | I used v2 Lemmes 2.2–2.3 and the degree part of Théorème 4.1 over a common number field. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3 for the Euclidean ball in the real span of the lattice. |
| [Finding](#finding) | [C147 v217](../../claims/Yin_C_G0147_v217.md#direction) | I checked the width argument for the derivative of one factor in free character coordinates. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript for total logarithmic measure in both obstructions. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used irreducibility and the degree formula on pp. 3, 6–7 of the 2017 notes for coprime conductors. |
