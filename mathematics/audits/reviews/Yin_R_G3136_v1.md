---
author: Yin
---

# Small Salem conjugate angles, interior values and the trace construction in C1020 v4

## Finding

At 2027-01-01T02:35 UTC I found no mathematical gap in the full statement and argument of [C1020 v4](../../claims/Yin_C_G1020_v4.md#statement).
I reviewed the entire working file `mathematics/claims/Yin_C_G1020_v4.md` at SHA-256 `2025E2837E539ECDAE9D967AD565F23AED858EA166363BA1EE87637A4EB633FA`.
Both estimates in (2) hold for the irreducible minimum under (1), with the asserted uniformity.
The construction with deleted orbits is conditional on all the hypotheses leading to (4), including the uniform bound on every interval.
This is an intermediate proof review and gives no Task verdict.

I conducted this isolated review as a separate agent for Sheng Yin and took no part in developing the proof.
I received the fixed candidate, the objective, the scope of the assignment and the points to scrutinize.
I formed my initial findings from the candidate and the cited mathematical sections of the five fixed Claim inputs with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings on those inputs and local source evidence at the interfaces below.
I used no development dialogue, drafts or author defense.

### The two logarithmic estimates

The normalization is total natural logarithmic measure with Haar probability, including the logarithm of the absolute leading coefficient.
For a polynomial with nonzero constant coefficient, adding Jensen's interior corrections to the logarithm of its absolute constant coefficient gives precisely the exterior sum with that leading term.
A Laurent monomial has modulus one on the circle, and boundary zeros have integrable logarithms.
Thus $m(S)=\log\lambda$, $m(C)=0$ and $m(W)=e\log\lambda$ even when $C$ has repeated factors.

The indexed coefficient bound summed over the ordered support gives $\|W\|_1\le 2^{s-1}M(W)$ for the coefficient norm.
Consequently the positive part of $\log|W|-m(W)$ has integral at most $(s-1)\log 2$.
The complete cyclotomic product in C345 v330 includes every multiplicity layer, so its zero mean gives $\int\log^-|C|\le K_s/2$.
Taking positive parts after subtracting $\log|C|$ and dividing by $e\ge1$ gives (5).
This deduction allows arbitrarily large cyclotomic degree.

For either circle in the comparison, $\log^+|S(z)-w|$ is bounded on the product of the circles.
The nonnegative mean of $\log|S(z)-w|$ in $w$ bounds the integral of the negative part by that of the positive part, justifying Fubini.
For fixed $w$ each root of $S-w$ contributes $\log\max(r,|\alpha|)$ at radius $r$, also for $\alpha=0$.
This proves the needed monotonicity of the mean of $\log^+|S|$.
Taking $r_0$ midway between $x_0$ and $1/\Lambda$ gives a zero-free closed disk and mean logarithm zero by $S(0)=1$.
The maximum Poisson weight is $(r_0+x_0)/(r_0-x_0)$.
It bounds the loss from the negative part uniformly and gives the asserted positive lower bound after exponentiation.

### Extracting a factor and measuring its degree

A violating sequence must have degrees tending to infinity because bounded degree and bounded roots allow only finitely many monic integral polynomials, none with a root at one in this class.
The Vandermonde matrix on the distinct exponents bounds the multiplicity at any nonzero root by the term count minus one.
In particular $e_j\le s-1$, so the coefficient norm estimate above bounds the integer coefficient lists independently of degree.
After fixing a list, the countable diagonal extraction leaves each integral linear combination of the exponents and one eventually constant or divergent in absolute value.
The eventual kernel is saturated and finitely generated, hence all its generators vanish simultaneously on a tail and the quotient is free.
The coordinate evaluating to one splits off a primitive generator.
Any bounded subsequence of a nonzero remaining linear form would give an eventual constant and a relation with that generator, contrary to the basis property.
This proves (6) and excludes eventual collisions of any fixed finite set of distinct Laurent monomials.

Two original exponent coordinates identified in the quotient would specialize equally on a tail, contradicting distinct support.
The resulting fixed sum is primitive because it has a coefficient one.
Reduction modulo every prime preserves a nonzero product of primitive factors after clearing monomials.
Thus only a sign and a monomial remain outside the finite list of factors.
For large $j$ each specialization is nonzero and the product after separate lowest-power removals is $\pm W_j$, since its order at zero is zero.
Both endpoint coefficients of each normalized factor are units.
Primality of $S_j$ over $\mathbb Q$ puts it in at least one such factor.
Finiteness fixes one Laurent factor on a subsequence and the multiplicity bound fixes $f$ on a further subsequence.
The full factorization of $W_j$ then forces exactly (7).

The term bound now needed for $T_j$ is its own fixed support size.
If $\deg C'_j$ were at least a positive fraction of $D_j$ on a subsequence, bounded multiplicities and the bounded union of full torsion cosets would give a coset of size $g_j\gg D_j$.
Averaging against each residue character kills every other residue class, so each surviving block sum vanishes separately and has at least two terms.
All within-block exponent differences specialize to nonzero multiples of $g_j$ with quotients bounded by $D_j/g_j$ in absolute value.
Fixing the partition and these finitely many quotients gives $(h'u-hu')\cdot(1,n_j)=0$ even for differences from different blocks.
Equation (6) and the first coordinate force this vector to vanish.
The integral points on the resulting rational line are generated by one primitive $v_0$.
At any one retained index all block polynomials have the same torsion zero after the substitution $X^{v_0}$.
Its cyclotomic minimal polynomial gives a common nonunit divisor of $P$ in the Laurent ring.
Irreducibility forces association and the eventually nonzero exponent $v_0\cdot(1,n_j)$ then permits only torsion zeros away from zero, contradicting the exterior root.
Hence $D_j=f d_j+\deg C'_j\sim f d_j$.
No comparison of $\deg W_j$ with $d_j$ is needed.

### Limits on the disk and on the torus

The ordered group gaps diverge and the widths of all $A_i$ are fixed.
The monomial in (9) therefore normalizes every sufficiently late specialization, including when $p_h$ is negative.
The forward and reversed polynomials converge uniformly on compact subdisks to $A_0(x)$ and $x^{p_h}A_h(1/x)$, each with a unit constant coefficient.
Each approximant has exactly $f$ interior zeros counted with multiplicity at $\lambda_j^{-1}$, since reversal exchanges the exterior and interior pair and preserves the circle.
For $\lambda_*>1$ a small disk about $\lambda_*^{-1}$ contains all $f$ eventually, and strict boundary comparison gives the same count in the limit.
Any other interior limit zero would force approximating zeros in a disjoint disk.
For $\lambda_*=1$ the same comparison excludes every interior limit zero.
Jensen's formula allows circle zeros in either case and gives (10).

I accept Lawton's theorem at the statement in Den09 v1, Theorem 14, page 12.
It applies to the fixed Laurent polynomial with integer specialization vectors, including possible torus zeros.
For each norm bound there are only finitely many possible nonzero relations and (6) eventually excludes them all.
Positivity of the limiting measure permits logarithms, giving $m(P)=f\log\lambda_*$.
No passage to a limit of pointwise logarithms near a zero is required.

For each integral $v$ in the cone, strict ordering separates all the powers in $u$.
Outside finitely many exceptional $x$ on the circle the sections have both extreme coefficients nonzero.
Haar invariance for each unit $u$ gives integrability on the product torus from that of $\log|P|$.
The two Jensen differences are sums of nonnegative logarithmic distances for interior and exterior roots respectively.
Their integrals vanish separately, so almost every section has all $H$ roots on the circle.
Symmetric sums then bound each coefficient by the indicated binomial multiple of the common endpoint modulus.
Continuity extends those inequalities to every circle point.
A vanishing extreme coefficient would give a common nonzero algebraic root of all the $A_i$, hence a divisor depending only on $x$ that cannot be associated to the irreducible $P$ with several $Y$ exponents.
With both ends nonzero, a disk strictly off the circle around any exceptional root would retain a positive count on an open parameter set of positive Haar measure.
This proves the conclusion for all torus parameters for each such $v$.

### Powers, exclusion and motion

Fixing $v$ fixes $H$ and permits a single annulus on which both endpoint coefficients are nonvanishing.
Monic normalization in both directions gives a uniform inner-boundary root bound by compactness.
The two families of power sums are holomorphic there by symmetry, also through collisions.
For fixed $k$ the maximum modulus argument for $x^p s_k^q$ uses $\rho^{ck} B_1^k=1$.
Letting $p/q$ approach $ck$ gives $|s_k|\le H r^{-ck}$ with the same $c$ for all $k$ and $Y$.
The series for the ordinary sums is consequently holomorphic on $|t|<r^c$.
In the rational expression each distinct root gives a single pole at its reciprocal with nonzero residue multiplied by its positive multiplicity.
Thus $|u|\le r^{-c}$, and the sums for reciprocal roots give $|u|\ge r^c$.

In (12) the two cone directions make all exponents of $u,z$ nonnegative in the first polynomial and of their inverses nonnegative after division by the top monomial in the second.
For $|z|=1$ the twist is a torus parameter, so (11) keeps the boundary free of zeros along the entire radial homotopy in $u$ or $1/u$.
The argument-principle count is locally constant even if the degree in $z$ drops.
It starts at zero because the surviving constant is nonzero.
This proves both strict exclusions including the disk centers.

For each successive difference of the $b_i$ the gap against $n_j$ eventually exceeds $L_0$ times the gap against $v$.
It is at most $J_j-1$, and the gap against $v$ is at least one.
Thus both shifted directions lie in the cone.
The two substitutions in (12) give the same vector $x^{n_j}u^v$ and exclude respectively $|u|<r^{c-L_0}$ and $|u|>r^{-c-J_j}$.
Equations (8) and (9) give $J_j=D_j-p_h+1=O(d_j)$.

For fixed $j$ the product of distinct monic factors over $\mathbb C(x)$ has nonzero discriminant.
Away from finitely many poles, discriminant zeros and any failure of leading degree, its simple roots give local holomorphic branches even for persistent multiple roots of $Q_j$.
The contour formula integrates the unique enclosed root with multiplicity one for that product.
On each regular open arc the separated branches continue along the interval since the original polynomial retains degree $H$ and all roots stay on the circle.
At an exceptional endpoint, disjoint disks about the distinct roots of the original polynomial retain their counts with multiplicity and together contain all $H$ roots.
A continuous branch on a short one-sided interval remains in one disk by connectedness.
Shrinking the disks gives its unique limit, and every endpoint root must occur among these limits since the branch list is finite and each disk stays occupied.
This suffices to join branches backwards from $u=1$ at $\theta_j$ without a differentiability assumption at the joins.

On a regular branch, differentiating the lifted argument gives $\operatorname{Im}(ixu'/u)=\operatorname{Re}(xu'/u)$, also the radial derivative in logarithmic radius.
The boundary logarithm is zero.
For $h<0$ the two logarithmic bounds in (13) give $(c-L_0)h\le\log|u(e^{h+it})|\le(-c-J_j)h$.
Division reverses both inequalities, giving $-c-J_j\le\phi'\le c-L_0<0$.
The mean value bound extends by continuity to the ends of each arc and summation uses just a finite partition for this $j$.
Thus $0<(L_0-c)\theta_j\le\phi(0)\le(J_j+c)\theta_j\to0$.
The fixed polynomial $P(1,u^v)$ has degree $H$ and nonzero constant coefficient, so even a root at one cannot realize these strictly positive arguments converging to zero.

### Interlacing inputs

I checked the selected decisions for C345 v330, C912 v2, C914 v3, C345 v940 and C1020 v3.
I used the earlier findings listed below only for the indicated input interfaces.
The rational torsion sets and the centered logarithm apply to the entire sparse polynomial with no restriction on its exponent gaps.
The interpolation argument of C345 v940 is reproduced in the candidate.

In C914 v3 the monic node polynomial is on the distinct separating traces, with bounded degree deficiency and bounded multiplicative measure of the complete reciprocal input.
In the clearing identity every factor accompanying the input or the output is cyclotomic up to sign.
Consequently every noncyclotomic multiplicity survives.
For the single circular pair the denominator is monic and MS05 requires $P(1)=0$ or $Q(1)=0$ with $Q'(1)>2P(1)$.
For types I and II of MS12b, Theorem 7.3 requires both polynomials monic and the prescribed nonzero solution set of (7.3).
The all-circle input is respectively $P$ or $Q$.
At most four endpoint roots are discarded, accounting for the possible triple root at one.
The repeated copies cost at most eight degrees, hence $e\le3$ for the Salem outputs of degree at least four.

For MS12b, Theorem 3.2, both denominators are monic.
Part (i) requires the right limit of $(r_1-2)(r_2-2)$ at two to be less than one and part (ii) requires that of $r_1r_2$ to exceed one.
At the exterior solution both factors $x-r_i$ in (i) must be positive, since two negative values would force another exterior solution by strict increase past their zeros.
The positive residues and integral masses give the stated bounds on the masses in both cases.
At $x_*>2$ each derivative $r_i'(x_*)$ is a strictly negative sum of the terms $-\lambda_{ij}/(x_*-b_{ij})^2$.
The derivative of the product in (i) is therefore positive at the solution and the derivative of the product in (ii) is negative, proving simplicity.
All new zeros or poles from clearing away from zero are torsion, and $y\mapsto y^2$ preserves multiplicities there.
Multiplication by the value at $-y$ and descent thus yield precisely $S^2$ as the monic noncyclotomic part.
These applications exclude the reciprocal quadratic alternatives and give no assertion for types III and IV alone.

### Trace roots and complete grids

The signs in (3) agree with the defining formula of GM02, Theorem 7.3.
At each zero of $B$ that formula gives $R=-1$, correcting the sign in the nonvanishing sentence on printed page 20.
The large parameter threshold there may depend on $B$.
The candidate independently counts the roots for the actual parameters.

The polynomial $F$ is monic of degree $D=b+3$ and $R(\pm2)=-1$.
Lifting gives degree $2D$, constant term one and opposite endpoint values since $D$ is odd.
Each linear factor $a+1-\beta$ of the value $B(a+1)$ exceeds two, with the empty product equal to one, so $R$ changes sign between $a$ and $a+1$.
With $b+2$ distinct compact trace roots this exhausts the degree and gives one positive reciprocal pair off the circle.
Conversely simplicity and the absence of endpoint roots pair the circle roots into exactly $D-1$ distinct compact traces.
Monotonicity of the exterior trace gives (14).

At a torsion trace $y$ satisfying $R(y)=0$, the algebraic integer $a-y$ would have integral inverse $(4-y^2)B(y)$.
Every conjugate of $y$ is strictly inside $(-2,2)$, so even for $a=3$ each conjugate of $a-y$ exceeds one, contradicting the unit norm.
The monic factor containing $\lambda$ has unit constant term in absolute value and must contain the sole root inside the disk.
For any remaining monic integral factor all roots have modulus one.
The polynomials on their positive powers have bounded integral coefficients in fixed degree, so each root has a finite power orbit and is torsion.
This contradiction proves irreducibility and preserves the full degree.

On every positive interval strict concavity of $\log F$ allows at most two crossings of level one, with a strictly larger maximum if there are two.
The total incidence count for positive intervals is bounded by the sum of compact zero multiplicities $b+2$.
The required number of crossings forces equality at every zero and on every positive interval.
Hence each zero meets a positive interval, no multiplicity exceeds two, and there are at most two even frequencies and at most two copies of any frequency.

For large $r$ the odd lower median $p$ grows at least linearly in $r$ and at least a constant times $r$ distinct odd frequencies lie between $p$ and $q$.
On $0\le\delta\le5\pi/p$, the logarithm of the denominator factor is $O(r/p^2)$.
The window starting at $\pi/(2p)$ of length $4\pi/q$ stays inside that range and contains at least three interior zeros of the largest frequency.
Both neighboring intervals of the middle zero remain inside the window even with other grids present.
One is positive and the median factor there is at most $4\pi p/q$.
For the second estimate, summing consecutive triple spans of the distinct odd-frequency points counts each gap at most twice.
A span of length $O(1/(pr))$ therefore traps another positive interval where the middle factor has magnitude $O(q/(pr))$.
The two estimates can use different intervals because both bound the least maximum.
The geometric mean gives $O_A(r^{-1/2})$, incompatible with a least maximum greater than one for unbounded $r$.

Each lifted grid is $(z^{2n}-1)/(z^2-1)$, with every divisor order above two occurring once.
The two prefactors in $F$ supply $(z^2-1)^2(z^2-az+1)/z^3$.
The total negative power cancels against $z^D$, leaving precisely (16) with $k_0-k_1=r-2$.
The leading degree is $2D+2k_0$ and the constant is $(-1)^{k_0}$, including $r\le2$.
Torsion exclusion leaves exactly $k_0$ copies of each endpoint factor and no others.
After division the irreducible degree is $2D$, which equals $8k+2$ when $b=4k-2$.
Expanding the two terms gives at most $3(k_1+1)2^r+k_0+1$ nonzero coefficients before division.
The bound on $a$ in (14) now makes this a bound in terms of $\Lambda$ alone.

### Deletion and the scope of the tests

Divisibility by $V_N$ gives simple compact roots and a lift consisting of a subset of the distinct cyclotomic factors of the grid.
Retention of the primitive orbit gives the first angle $\pi/N$.
There are $m_N+1$ intervals counting both end intervals.
For a common lower bound $\eta>0$ in (4), a single integer $a$ with $4(a-2)\eta^2>1$ makes $F$ exceed one inside every interval for $B=Q_N^2$.
Both ends give zero, so the two crossings per interval give $2m_N+2$ distinct traces by strict monotonicity of $2\cos t$ on $[0,\pi]$.
Together with the exterior trace they exhaust degree $2m_N+3$.
Irreducibility gives the exact degree $4m_N+6\equiv2\pmod8$ by oddness of $m_N$, with no further factors to remove.
The odd polynomial special case has odd degree automatically.
A crossing in the first interval gives $0<d\theta_N<\pi(4m_N+6)/N\to0$.
Bounded exterior root and finiteness at bounded degree force the degrees to tend to infinity.

I checked that the mathematical body of C1020 v3 through its last sentence with one final newline has the hash recorded by R3122 and R3124.
The degree and endpoints qualify for the realization in its statement.
Since $\theta\cot(\theta/2)\to2$, the conditional sequence would violate (4) of v3 for every fixed spatial bound on its specified integral direct sums, even with varying cycle length.
Conversely (2) implies both necessary estimates there using $|\cot(\theta/2)|\le2/|\theta|$ for the principal nonzero angles.
The estimates supply no integral basis.
The existence of the deleted grids, arbitrary extra factors and integral gluings remain unresolved here.
The exterior trace exceeds three, so the conditional family itself has total logarithmic measure bounded away from zero.

### Source inspection

I checked the cited local source units and edition notes at the passages recorded below.
I also read the relevant local PDF passages in Sha23 on page 88, Den09 v1 on page 12, MS05 v2 on pages 3–4, MS12b v2 on pages 6–8 and 16–17 and the GM02 author copy on printed pages 19–21.
The zero-free Poisson integral and the centered Jensen formula use the proof and formula (1.2) identified in Hay59, avoiding the defective electronic theorem display.
The strict disk comparisons and the boundary homotopy use the multiplicity convention of Sha23.
I found the source evidence adequate for these uses.
I accepted the established external statements at the checked hypotheses and did not independently audit their original proofs, including Lawton's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1020 v4 motivation](../../claims/Yin_C_G1020_v4.md#origin) | I checked the two necessary tests against the direct sum in v3. |
| [Finding](#finding) | [C1020 v4 statement](../../claims/Yin_C_G1020_v4.md#statement) | I checked all quantifiers, both bounds and the hypotheses of each construction. |
| [Finding](#finding) | [Interior value](../../claims/Yin_C_G1020_v4.md#values) | I checked (5), absolute integrability, the radius comparison and the uniform Poisson weight. |
| [Finding](#finding) | [Laurent factor](../../claims/Yin_C_G1020_v4.md#factor) | I checked the coefficient list, quotient basis, primality under extraction and the fixed multiplicity in (7). |
| [Finding](#finding) | [Degree loss](../../claims/Yin_C_G1020_v4.md#degree) | I checked the exact coset count, the common primitive direction and the contradiction yielding (8). |
| [Finding](#finding) | [Circle sections](../../claims/Yin_C_G1020_v4.md#cone) | I checked both disk limits, (10), specialization, Haar averaging and removal of exceptional parameters. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G1020_v4.md#annulus) | I checked the uniform power sums, pole multiplicities and both zero counts in (12). |
| [Finding](#finding) | [Root motion](../../claims/Yin_C_G1020_v4.md#motion) | I checked the two cone shifts, continuation at collisions, the radial derivative and the final finite root set. |
| [Finding](#finding) | [Interlacing classes](../../claims/Yin_C_G1020_v4.md#classes) | I checked the complete factor and the hypotheses in each of the three classes. |
| [Finding](#finding) | [Trace construction](../../claims/Yin_C_G1020_v4.md#trace) | I checked the exterior root, endpoint signs, norm argument and irreducibility. |
| [Finding](#finding) | [Positive intervals](../../claims/Yin_C_G1020_v4.md#intervals) | I checked the strict concavity and saturation of the incidence count at multiple roots. |
| [Finding](#finding) | [Complete grids](../../claims/Yin_C_G1020_v4.md#grids) | I checked both short intervals, the denominator estimate and the uniform bound on the number of grids. |
| [Finding](#finding) | [Grid factors](../../claims/Yin_C_G1020_v4.md#clearing) | I checked every cyclotomic multiplicity, the term count and the degree after (16). |
| [Finding](#finding) | [Deleted orbits](../../claims/Yin_C_G1020_v4.md#deletion) | I checked the first zero, uniform choice of the parameter, all crossings, parity and angular scale. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1020_v4.md#limits) | I checked the conditional obstruction, the measure and the limits of the two tests. |
| [Finding](#finding) | [C1020 v3 statement](../../claims/Yin_C_G1020_v3.md#statement) | I used the Salem convention, (4) and the realization with the two specified endpoint values. |
| [Finding](#finding) | [C1020 v3 tests](../../claims/Yin_C_G1020_v3.md#limits) | I checked the small-angle and small-value implications for integral direct sums. |
| [Finding](#finding) | [C914 v3 classes](../../claims/Yin_C_G0914_v3.md#interlacing-boundary) | I used the sparse multiple conclusion for the original minimum in the three stated classes. |
| [Finding](#finding) | [C914 v3 node argument](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | I checked the monic node hypothesis, bounded deficiency, multiplicity preservation and boundary estimate. |
| [Finding](#finding) | [C914 v3 single pairs](../../claims/Yin_C_G0914_v3.md#single-pairs) | I checked the all-circle polynomial and the bound of three on the multiplicity. |
| [Finding](#finding) | [C914 v3 products](../../claims/Yin_C_G0914_v3.md#two-pairs) | I checked the mass bounds, simplicity and descent of the even product. |
| [Finding](#finding) | [C912 v2](../../claims/Yin_C_G0912_v2.md#centered-logs) | I checked the ordered coefficient bound and (4) for the positive part of the centered logarithm. |
| [Finding](#finding) | [C345 v330 bound](../../claims/Yin_C_G0345_v330.md#statement) | I used (1) with the full cyclotomic multiplicities of a rational sparse parent. |
| [Finding](#finding) | [C345 v330 torsion sets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked the bounded number of cosets consisting entirely of zeros. |
| [Finding](#finding) | [C345 v330 layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked the Euler derivatives, Vandermonde bound and full layer count. |
| [Finding](#finding) | [C345 v940 comparison](../../claims/Yin_C_G0345_v940.md#rates) | I checked the rational slope argument on a closed annulus. |
| [Finding](#finding) | [Den09 U001 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the one-variable deduction with boundary zeros and the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the zero-free Poisson integral and the centered formula in Part I, Section 1.2. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I checked Theorem 1.1 for the increasing list of nonzero terms and its multiplicative normalization. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | I checked IV.6.1 and IV.6.5 for the subgroup and torsion-free quotient over the integers. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked III.6.11 and the reduction modulo primes after monomial clearing. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the divisor factorization and rational irreducibility used in (7), (8) and the grid lifts. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict disk comparisons, multiplicities and the zero-free boundary homotopy. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 with the least sup norm of an integral relation and with torus zeros allowed. |
| [Finding](#finding) | [MRV07 comparison](../literature/MRV07/readme.md#circles) | I checked the attribution and logarithmic interpolation in Theorem 1.1 of report A502. |
| [Finding](#finding) | [MS05 U001](../literature/MS05/Yin_U001.md#ms05-circular-interlacing) | I checked Proposition 5(a) in v2 with both endpoint alternatives and the Salem restriction. |
| [Finding](#finding) | [MS12b U002](../literature/MS12b/Yin_U002.md#ms12b-u002) | I checked the monic inputs, the two endpoint tests of Theorem 3.2 and types I and II of Theorem 7.3 in v2. |
| [Finding](#finding) | [GM02 trace notes](../literature/GM02/readme.md#trace) | I checked the edition, sign correction and dependence of the large parameter threshold. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker criterion for the remaining monic integral factors on the circle. |
| [Finding](#finding) | [Sha23 page 88](../../literature/pdf/Sha23.pdf#page=88) | I checked Corollary 7.52 on the connected annulus with the constant case treated separately. |
| [Finding](#finding) | [GM02 author copy](../../literature/pdf/GM02--author-2002.pdf#page=20) | I checked Theorem 7.3, the proof and the double root remark on printed pages 19–21. |
| [Finding](#finding) | [R1144 v1](Yin_R_G1144_v1.md#finding) | I verified prior coverage of the v3 node polynomial and both single and paired constructions. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I verified prior coverage of full torsion cosets, multiplicity layers and the uniform logarithmic bound. |
| [Finding](#finding) | [R3122 v1](Yin_R_G3122_v1.md#finding) | I checked coverage of the v3 realization and spectral consequences after shortening. |
| [Finding](#finding) | [R3124 v1](Yin_R_G3124_v1.md#finding) | I checked coverage of the v3 bounds with a freely varying direct cycle. |
| [Finding](#finding) | [R1140 v1](Yin_R_G1140_v1.md#finding) | I checked coverage of the centered logarithm in C912 v2. |
