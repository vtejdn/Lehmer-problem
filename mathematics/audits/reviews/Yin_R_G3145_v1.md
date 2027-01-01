---
author: Yin
---

# Independent review of the vertex bounds for additive Chebyshev cycles

## Finding

I found no mathematical gap in the full proof of (2) and (3) in [C1021 v4](../../claims/Yin_C_G1021_v4.md#statement).
For fixed $A$, the ratio and the total logarithmic measure have the asserted positive lower bounds at each nontorsion lift, uniformly in the length, all powers and the allowed constants.
The positive lower bound for absolute height uses the additional common upper bound $D$ on the powers.
The factor assertion concerns factors of the complete coordinate lifts, including a single surviving copy.

I completed this intermediate review at 2027-01-01T03:21 UTC as an isolated Codex reviewer delegated for Sheng Yin.
I had no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1021_v4.md` with SHA-256 `CE9E562DF3E062EF0208AE1FB800589683DB62B5866E1388C70F137153FDBB90`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant fixed decisions, earlier findings and local source evidence at the interfaces described below.
I used no development dialogue or author defense.
This review makes no adoption or Task decision.

### From finite solutions to two limiting recurrences

The recurrence gives $C_2=X^2-2$, and induction gives the trace identity, monicity and the missing term of degree $d-1$.
Even for $d_i=2$, the new additive right side has degree at most one.
For distinct indices the two reductions of $U X_i^{d_i}X_j^{d_j}$ both permit the next reduction to $U B_i B_j$, with $B_i,B_j$ the respective replacements.
All intermediate terms after a replacement have lower total degree, so induction gives a well-defined linear reduction killing the ideal and fixing the reduced monomials.
This proves freeness over the integers with rank $N=\prod_i d_i$.

A nonzero evaluation functional gives a joint eigenvector on the dual.
Conversely, successive invariant eigenspaces and induction modulo a common eigenline give a simultaneous triangular form whose diagonal tuples satisfy the defining equations.
Thus $Z^N\det(T(Z)I-M_i)$ is a product of the reciprocal quadratics of actual solutions, with repetitions allowed.
Both roots are integral and mutual inverses, including double roots over $\pm2$.
Every simultaneous embedding of the chosen coordinates extends to a common splitting field containing the whole solution.

At a maximizing embedding the left side of (1) has modulus at least $e^R-e^{-R}$, and each adjacent trace has modulus at most $2e^{R/2}$.
The quadratic in $e^{R/2}$ in (4) is positive and increasing from $A+5$ onwards.
In particular $d_iH(z_i)\le R_A$ bounds both lifts, their inverses and every trace of a power through $d_i$ at every embedding.
The unit norm makes the positive and negative logarithmic parts have equal means.
Thus both $h$ and $H$ scale by the absolute power and are invariant under torsion multipliers, even when the degree changes.
Kronecker's criterion gives positivity for nontorsion units.

For a sequence violating the uniform ratio, the minimum exists on each finite set of nontorsion vertices and a tie can be resolved by maximizing $H$.
Then $h(z_0^{d_0})\le R_A h(z_0)/H(z_0)\to0$, which also forces $h(z_0)\to0$.
For a failure of (3) the corresponding estimate is $h(z_0^{d_0})\le D h(z_0)$.
The two contradictions require different selections.

Pass to nested subsequences at the countably many signed positions of the periodic extensions and take the diagonal.
At each position the integer constant stabilizes, and the degree either stabilizes or escapes every finite bound.
Every prescribed finite prefix before the first escaping degree on either side is therefore exact eventually on this same sequence.
The two initial neighbors are $Y$ and $S-Y$ simultaneously, since $w^E=z_0^{d_0}$ in both choices of base.
Coinciding cyclic indices preserve these identities.
At an escaping degree the bound $H(z_j)\le R_A/d_j$ puts every limiting trace in $[-2,2]$, which $C_2$ preserves.
Consequently every fixed step and all its allowed digit traces satisfy the common bound on the same limit set.
This uses eventual agreement for each finite prefix and a bound independent of its length.

For the one or two base units the tuple height tends to zero by the sum bound.
A fixed proper Laurent zero set containing infinitely many base points would contain one proper torsion translate carrying a further subsequence by Bil97, Theorem 5.1.
Restriction of the coordinates to its smaller torus gives an integer dependence of their characters, hence a fixed nontrivial torsion monomial.
In one variable this contradicts nontorsion, and in two it forces $k d_0+l=0$ infinitely often with $d_0\to\infty$ and $(k,l)\ne(0,0)$.
The theorem is applied separately to each fixed zero set.

If both first degrees escape, the two adjacent heights also vanish.
The triple with output $z_0^{d_0}$ lies on one fixed Laurent equation after stabilization of $a_0$.
On a contained torsion translate through a sufficiently late triple the output character has nonzero exponent, distinct from its negative and from the constant character.
Its nonzero coefficient forces a match with one of the four signed neighbor exponents even if some terms cancel.
The matching neighbor has the same ratio and $d_0$ times the central $H$, contradicting the tie rule.
This case cannot occur for bounded degrees.

### Construction and use of the monic equation

In each direction the degrees in $Y$ multiply by the successive step degrees, including every artificial step.
The leading coefficients in the positive and negative directions are respectively $1$ and $(-1)^{D_{-,j}}$.
Using only positive digits gives the negative side the factor $(-1)^l$ before the sign correction in (6).
The empty product gives degree zero.
Each digit trace has a common bound even for arbitrarily large digits, and at most $1+\log_2 l$ factors occur for $l>0$.
This gives polynomial norm growth without raising the common bound to the sum of the digits.

Each coordinate of a base exponent in a step of degree $D_{\pm,j}$ has absolute value at most $E D_{\pm,j}$ by induction and the width of $x$.
The weighted top terms come only from the first neighbors and subsequent leading powers, since $x$ has weight below $2E$.
Thus the top forms are $Y^l$ and $(Y-w^E)^l$, with no dependence on $u$.
On the whole base torus a sufficiently large $|Y|$ makes both first moduli large compared with $|x|$.
The lower bound $(|X_j|-1)^2-1$ for the next power trace dominates $2|X_j|+A$ past a fixed threshold.
The moduli then grow in both directions and every positive digit trace is nonzero, giving the required common zero bound.

Repeated columns remove the $k$ highest degrees of the determinant.
For $Y^{n-k}$ the highest possible $w$ exponent is $E\sum_{j=0}^k j$.
Its determinant has columns $(-1)^j\binom{(k-i)m}{j}$ and magnitude $m^{k(k+1)/2}$, since the node differences contribute the extra $\prod_j j!$ canceled by the leading coefficients of the binomial polynomials.
The top coefficient is independent of $u$, so division by its signed value normalizes the last lexicographic term.
The root bound estimates column $j<k$ by $\binom nj B_A^j$, and the last column costs $O_k((n+1)^{2C})$.
For fixed $k>2C+2$ the normalized norm is $O_k(n^{2C-k})$ with the other data fixed.
Choosing $m>1$ sufficiently large gives positive degree and norm below one.
The first test of C1021 v3 allows complex coefficients.
The separate family $P_{+,l}$ is integral and monic with the required exponent and norm bounds.

I checked the proof of C1021 v3 with these inputs.
Unit norms concentrate the base moduli at one, and the union bound applies to each fixed list of conjugate rows under one common automorphism.
Compactness gives the enlarged column bounds near the torus.
The triangular substitution by powers of the small polynomial has determinant one on every row set, so the negative logarithmic bound contradicts the integral norm of an original nonzero minor.
For a fixed list, Galois invariance gives rational dependence coefficients when rank drops.
Writing a reduced coefficient as $a/b=U/V$ in integral minors makes $V/b$ a nonzero algebraic integer by Bézout, so some embedding bounds $|a|,b$ by the common bound for the minors.
Extraction fixes a relation and then an irreducible factor of positive $Y$ degree.
A coprime second relation would give a forbidden base relation by clearing denominators.

In the second comparison the extra width $T$ at each lower level absorbs the shifts by $T/3$ in the basis change and by $2T/3$ in shifted multiples of the factor.
Additivity of coordinate extremes gives the indicated kernel basis.
Primitivity keeps multiplication injective modulo every prime even if the top coefficient disappears, so the maximal minors have gcd one.
The complementary minor identity then makes $\Delta/D_R$ integral.
Orthogonal residuals in a top block are products of the leading coefficient $a$ with a Laurent polynomial of last coefficient one.
The logarithmic integral gives the lower bound $\exp m(a)$ for each distance, and the block minor losses after division by the number of relations are $O(\log m/m)$.
The complementary upper bound contributes $O(\log q/q)$ after the tuple limit at each fixed $q$, forcing $m(a)=0$.

A missing regular root would give a smooth supported quotient vanishing on the extracted limit set.
Its Fourier tails decay faster than any power.
The regularly spaced translates replace a positive fraction of the columns with a Hermitian block bounded below by half the positive constant Fourier coefficient.
With a replaced fraction at least $c>0$ in base dimension $p$, Fourier decay of order $A$ with $Ac>p+1$ beats the factorial loss.
The transformation is held fixed across conjugates.
This rules out a missing regular root.
The resulting coefficient bounds extend by density.
Positive width of $a$ would force equality in both extreme section bounds almost everywhere, putting all section roots on the circle and making them common zeros of the coefficients.
Primitive division and a cleared one-variable Bézout identity exclude this.
Thus $a$ is a signed monomial, and disks about exceptional roots retain positive counts at nearby regular bases.
Closedness supplies every such root in the same extracted limit set.

The result gives one fixed monic integral Laurent equation, irreducible over the rational function field, on one infinite subsequence.
Every root above every torus point inherits both directional bounds and the terminal conditions because the extracted limit set lies in the original one.
Different roots may be realized by different further sequences of simultaneous conjugates.

### The bounds at infinity and the root groups

In the two-variable case the top Laurent coefficients in $w$ and a nonzero coefficient of the discriminant exclude only finitely many $u$ on the circle.
Separability over the rational function field suffices.
The same $q$ bounds the equation $(-1)^r F(S-Y)$ by expansion since $\deg_w S=E\le q$.
With $w=v^{-b}$ and $s=bq$, multiplication by $v^{rs}$ after scaling the root clears all negative powers of $v$ in each equation.
For $q>E$ some lower coefficient survives at zero, and for $q=E$ the scaled sum tends to one.
Thus a nonzero leading value exists.
Small disjoint circles about the limiting roots have a positive minimum modulus for the limiting polynomial, so the perturbation preserves every count with multiplicity.

In each direction $s_{j+1}=d_j s_j$ and $s_{j-1}\le s_j/2$ include the initial choice $s_0=b$ or $0$.
Each scaled iterate is polynomial in $v$ and the first scaled coordinate.
Its power sums over all roots are polynomial in $v$ by symmetry.
The all-fibers bound gives $rB^k$ on the circle and hence on the disk for each power sum.
For a fixed $v,j$, the generating series has radius at least $1/B$.
An offending value would give a pole inside this disk, and equal values have positive multiplicities so their poles persist.
This gives a single bound $B$ for all iterates on all branches.

For $t=|v|$ and $\rho_j\ge s_j\log(1/t)$, the relative loss in the lower bound for $e^{\rho_{j+1}}$ is at most
$$
 t^{2d_js_j}+(B+A)t^{d_js_j-s_{j-1}}+t^{d_js_j}.
$$
The three terms account for the reciprocal power, the sum of the preceding trace and the constant, and the conversion back to a lift.
The middle term can be dropped at an artificial step.
Since $d_js_j-s_{j-1}\ge3s_j/2$, the logarithmic loss is bounded by $C_1t^{3s_j/2}$ with a single constant and a single sufficiently small radius, even for unbounded $d_j$.
An excess above twice this error grows by at least $3/2$ at each subsequent step as the threshold decreases.
The common upper bound $\log(B+1)$ precludes this.
The term $t^{2s_j}$ from the inverse lift is absorbed in (9).

After removing the full zero factor in either limiting polynomial, the remaining constant coefficient has modulus at most one by (9).
In the parameter case this holds on the entire circle by continuity from generic $u$.
Orthogonality makes the sum of the squares of its integral Laurent coefficients at most one, so a nonzero coefficient polynomial is a signed monomial.
The scalar integer case gives the same product modulus one.
Every nonzero leading root therefore has modulus one.

With the parameter fixed at a generic value when present, a separating circle for a first scaled root group remains free of zeros for all sufficiently small $v$.
Factoring inside the logarithmic derivative counts each value with multiplicity, and the reciprocal denominator expands uniformly on the contour.
Hence the group sum is holomorphic through zero even before simplicity is known.
Its circle mean is the group size times $c_j=c^{s_j/s}$.
Expanding the squared deviations and using (9) gives (10) since the mean cross term is twice the group size.
For fixed $j$, summing the nonnegative errors divided by the respective $t^{3s_j/2}$ gives a single angle with the required bounds in all nonzero groups of both directions.

The scaled discriminant has a finite order $L$ at zero, so bounded other differences give a lower bound of order $t^{L/2}$ for each pair of distinct first roots.
For small nonzero $v$ they are distinct.
Within a nonzero group the divided difference of the fixed iterate tends to $(s_j/s)c^{s_j/s-1}\ne0$.
Fixing $j$ with $3s_j/4>L/2$ before taking $t$ small contradicts the common-angle estimate for any pair in that group.
This proves simplicity without requiring bounds uniform in $j$ on those divided differences or a common exceptional radius for varying $u$.

### The first correction and integrality

For a simple group the lowest nonconstant term of its holomorphic branch and (10) give order at least $3s_j/4$ for $Y_j-c_j$.
The missing next-to-leading term of $C_{d_2}$ costs at least $2s_2$ in the scaled recurrence, and the previous trace costs at least $d_2s_2-s_1\ge3s_2/2$.
Since $3s_3/4\ge3s_2/2$, division at the nonzero power derivative yields $Y_2=c^d+O(t^{3ds/2})$.

For $U_*=c+c^{-1}v^{2s}$, the exact trace identity gives $P_v(U_*)=c^d+c^{-d}v^{2ds}$.
Subtracting this from $P_v(Y_1)$ leaves the correction with positive sign $\delta(x+a_1)v^{ds}$ and an error $O(t^{3ds/2})$.
The divided difference tends to $dc^{d-1}$, giving $Y_1-U_*=O(t^{ds-s_0})$.
Replacing the divided difference by that derivative costs $O(t^{ds-s_0+2s}+t^{2ds-2s_0})$ in the result, with both exponents strictly above $ds$ even for $d=2$.
This verifies (11).
If the first step is artificial, applying the same trace comparison to $C_{2^{j-1}}$ at any fixed later $j$ gives order at least $3s_j/4$ for $Y_1-U_*$.
It can therefore be made negligible through the order of any fixed genuine first degree on the other side.

For $q>E$ choose a nonzero leading value in either direction.
The paired leading values are $c,-c$, so their constants and inverse terms cancel.
The remaining order at least $3s/2$ contradicts the term $v^{s-bE}$ in the scaled sum.
Thus $q=E$, and the scaling arguments apply with $b=1$ and $s=E$.
Paired nonzero values must now be $e^{i\pi/3},e^{-i\pi/3}$ in some order.
Subtracting $1+v^{2s}$ leaves no term of order $s$ on the branch side, forcing $a_0=0$.

Take the least genuine first degree $d$.
In one variable the first remaining coefficient at $ds-1$ is the sum of $c^{1-d}/d$ over the contributing directions.
In two variables the coefficient of $u$ at order $ds$ is the same sum, including when $ds=2s$ after subtraction.
Each possible orientation fixes the leading root in the first limiting polynomial.
For each of the two values its occurrence is a Laurent polynomial condition in $u$, so it holds identically or at only finitely many points.
For an orientation occurring generically, comparison of the pointwise coefficients on infinitely many parameters gives a Laurent identity without any uniform limit interchange in $u$.
One summand is nonzero and two give $2\cos((1-d)\pi/3)/d\ne0$ for integer $d$.
Thus the paired values are zero and one generically.

If a genuine direction has leading value one for generic parameters, simplicity gives the limiting polynomial $U^{r-1}(U-1)$.
In the parameter case the same finite-or-identical argument fixes this polynomial over $\mathbb Z[u^{\pm1}]$ on the generic set where that direction carries one.
The scaled equation has coefficients integral in $v$ over the corresponding ring, and its derivative at the limiting root one is one.
Successive coefficient comparison determines every Taylor coefficient in that ring and specializes to the unique branch at each generic parameter.
After subtracting $1+v^{2s}$, formula (11) gives $1/d$ at $v^{ds-1}$ in one variable or at $u v^{ds}$ in two.
The latter comparison uses equality on infinitely many $u$, and the constant $a_1$ contributes no $u$ term.
Both coefficients contradict integrality for $d\ge2$.

### Return to the finite cycles

Each root must have its nonzero leading value on a direction terminal at the first step.
At most one such direction is available, so it is common to all roots.
Simplicity forces $r=1$.
The terminal neighbor is then an integral Laurent polynomial with highest $w$ term $w^E$, an identity in the remaining parameter by generic equality.
Reality on the whole circle forces the conjugate lowest term $w^{-E}$.
After subtracting $T(w^E)$, the remaining frequencies have absolute value below $E$.
At the $2E$ alternating extrema the signed differences are nonpositive and their sum is zero by the finite geometric sums.
They all vanish, and multiplication by $w^{E-1}$ gives a polynomial of degree at most $2E-2$, including the case $E=1$.
The identity on the torus therefore holds in the Laurent ring.

On the actual subsequence the original neighbor consequently has trace $T(z_0^{d_0})$ and is lifted by $z_0^{d_0}$ or its inverse.
Either choice preserves the central ratio and strictly increases $H$, contradicting the maximal tie choice.
For (3) bounded powers leave both directions genuine everywhere, contradicting the required terminal step directly.

A nontorsion unit has degree $e>1$ since the rational units are $\pm1$.
Its monic irreducible minimal polynomial is noncyclotomic.
Dim19 v1, Theorem 1 gives a conjugate of modulus at least $2^{1/(4e)}$.
Hence $m(p_z)=e h(z)\ge c_A e H(z)\ge c_A(\log 2)/4$.
The degree here is the degree of the individual factor, independently of its multiplicity in the coordinate product.

### Source evidence and scope

I found the cited evidence sufficient for the uses above.
I accepted the external statements at the recorded editions and checked their hypotheses and the local deductions from the cited inspections.
I did not independently re-audit the original books or papers.
Den09 supplies the normalized integral, and the root formula follows from centered Jensen in Hay59 after removal of any zero at the origin.
It retains the leading coefficient and multiplicities, with integrable circle zeros.
The height is the total measure divided by the individual degree as in Smy08.
The tuple applications use Bil97 in fixed dimensions at most three, and the house estimate uses the recorded 2019 statement.

I checked the selected decisions for C1021 v1, C1021 v3 and C1020 v4 against their applicable findings.
The SHA-256 of the first 23,028 bytes of C1021 v3 matches the digest recorded in R3143 and R3144.
C853 v1 has no selected assessment.
Only its elementary character calculation enters here, and I checked that calculation directly without assuming any pairwise nontorsion condition on the neighbors.
The earlier reviews supply context for these interfaces.
This finding gives no effective constants, extension to mixed or product couplings, or reduction of arbitrary integer polynomials to the additive cycles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1021 v4 context](../../claims/Yin_C_G1021_v4.md#origin) | I checked the change from the earlier character test to the two additive recurrences. |
| [Finding](#finding) | [C1021 v4 statement](../../claims/Yin_C_G1021_v4.md#statement) | I checked (1) through (3), both lifts, the factor quantifier and both uniformities. |
| [Finding](#finding) | [C1021 v4 selection](../../claims/Yin_C_G1021_v4.md#base) | I checked integral reduction, conjugate bounds, the two contradiction sequences and base avoidance. |
| [Finding](#finding) | [C1021 v4 directions](../../claims/Yin_C_G1021_v4.md#stops) | I checked simultaneous extraction, both stopping rules and the two small neighbors. |
| [Finding](#finding) | [C1021 v4 digits](../../claims/Yin_C_G1021_v4.md#digits) | I checked both signs, exponent widths, digit norms, weighted terms and zero bounds. |
| [Finding](#finding) | [C1021 v4 determinant](../../claims/Yin_C_G1021_v4.md#elimination) | I checked (7), the norm saving and both polynomial tests of the criterion. |
| [Finding](#finding) | [C1021 v4 restriction](../../claims/Yin_C_G1021_v4.md#branches) | I checked the hypotheses for every root over the whole torus in both base cases. |
| [Finding](#finding) | [C1021 v4 scaling](../../claims/Yin_C_G1021_v4.md#infinity) | I checked generic specialization, disk bounds and the uniform estimate (9). |
| [Finding](#finding) | [C1021 v4 groups](../../claims/Yin_C_G1021_v4.md#unit) | I checked the leading moduli, group means, common angles and discriminant separation. |
| [Finding](#finding) | [C1021 v4 coefficients](../../claims/Yin_C_G1021_v4.md#comparison) | I checked (11), all pairs, the Laurent parameter identity, integrality and terminal rigidity. |
| [Finding](#finding) | [C1021 v4 transfers](../../claims/Yin_C_G1021_v4.md#conclusion) | I checked the exact trace identity on the subsequence, both contradictions and the individual measure bound. |
| [Finding](#finding) | [C1021 v1 coordinate lift](../../claims/Yin_C_G1021_v1.md#statement) | I checked the characteristic polynomial and reciprocal lift conventions. |
| [Finding](#finding) | [C1021 v1 reduction](../../claims/Yin_C_G1021_v1.md#basis) | I checked that degree descent and the diagonal tuples apply to the new additive equations. |
| [Finding](#finding) | [C1021 v1 norm](../../claims/Yin_C_G1021_v1.md#height) | I checked embedding multiplicities, inversion, powers and torsion factors. |
| [Finding](#finding) | [C1021 v1 comparison](../../claims/Yin_C_G1021_v1.md#characters) | I checked the additive character match allowing a constant term. |
| [Finding](#finding) | [C853 v1 characters](../../claims/Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | I checked coordinate restrictions and independence of distinct Laurent characters. |
| [Finding](#finding) | [C1021 v3 criterion](../../claims/Yin_C_G1021_v3.md#statement) | I checked all input conditions and the common subsequence for the equation and all fibers. |
| [Finding](#finding) | [C1021 v3 rows](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked simultaneous embeddings, determinant bounds and fixed rational dependence. |
| [Finding](#finding) | [C1021 v3 factor](../../claims/Yin_C_G1021_v3.md#relation) | I checked the triangular substitution, factor extraction and eventual quotient rank. |
| [Finding](#finding) | [C1021 v3 index](../../claims/Yin_C_G1021_v3.md#index) | I checked the kernel, primitive minors, volume bounds and zero leading measure. |
| [Finding](#finding) | [C1021 v3 regular roots](../../claims/Yin_C_G1021_v3.md#branches) | I checked the cutoff quotient, Fourier decay and positive density of translates. |
| [Finding](#finding) | [C1021 v3 all roots](../../claims/Yin_C_G1021_v3.md#monic) | I checked denominator removal and inclusion of roots at exceptional bases. |
| [Finding](#finding) | [C1020 v4 contour](../../claims/Yin_C_G1020_v4.md#motion) | I checked the local root integral and its extension to the whole isolated group. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I checked the Haar and embedding weights used in the comparison in v3. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and probability Haar measure in Section 1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading term and boundary roots. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the unit height, degree normalization and Kronecker criterion. |
| [Finding](#finding) | [Smy08 and Dim19](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the degree and noncyclotomic hypotheses of Dim19 v1, Theorem 1. |
| [Finding](#finding) | [Bil97 height](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the normalized tuple height in (1) for the base and the triple. |
| [Finding](#finding) | [Bil97 Theorem 5.1](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | I checked finiteness of maximal translates and positivity on the nonempty complement. |
| [Finding](#finding) | [Mil22 embeddings](../literature/Mil22/readme.md#finite-splitting-field) | I checked the common finite Galois field, orbit weights and rational fixed field. |
| [Finding](#finding) | [Mil22 Theorem 5.36](../literature/Mil22/readme.md#symmetric) | I checked symmetric power sums over the polynomial coefficient ring. |
| [Finding](#finding) | [Mat96 Lemma 4](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the power determinant at distinct nodes of multiplicity one. |
| [Finding](#finding) | [Sha23 Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary perturbations and persistence of counts with multiplicity. |
| [Finding](#finding) | [Sha23 Corollary 7.52](../literature/Sha23/readme.md#polynomials) | I checked the maximum principle for polynomial power sums on a closed disk. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the boundary correction in the recorded edition. |
| [Finding](#finding) | [Tao11 Theorem 1.7.15](../literature/Tao11/Yin_U001.md#fubini) | I checked integration of the positive and negative logarithmic parts in v3. |
| [Finding](#finding) | [Hun74 Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked primitive products and descent of divisibility after localization in v3. |
| [Finding](#finding) | [R3143](Yin_R_G3143_v1.md#finding) | I compared the fixed equation and the coverage of all fibers in v3. |
| [Finding](#finding) | [R3144](Yin_R_G3144_v1.md#finding) | I checked the reviewed v3 prefix and the quantifiers for limiting conjugates. |
| [Finding](#finding) | [R3129](Yin_R_G3129_v1.md#finding) | I checked the prior scope for reduction, unit heights and the additive character argument. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I checked the earlier coverage of the local branch integral. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I checked the earlier separating circle and multiplicity scope. |
| [Finding](#finding) | [R394](Yin_R_G0394_v1.md#finite-sum-application-independent-finding) | I checked the original character argument retained in C853 at its stated scope. |
