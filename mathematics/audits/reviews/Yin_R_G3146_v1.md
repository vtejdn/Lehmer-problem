---
author: Yin
---

# Uniform gaps for additive Chebyshev cycles with variable powers

## Finding

At 2027-01-01T03:20 UTC I found no mathematical gap in the full [statement and proof of C1021 v4](../../claims/Yin_C_G1021_v4.md#statement).
I reviewed all 445 lines of the working candidate, with SHA-256 `CE9E562DF3E062EF0208AE1FB800589683DB62B5866E1388C70F137153FDBB90` over its 29,669 bytes.
I worked for Sheng Yin as a separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and source evidence for the particular uses below.

For each fixed $A$ the same positive constant in (2) works for all the indicated integer shifts, powers, lengths, solutions and nontorsion coordinates.
The positive absolute height bound in (3) assumes in addition that all powers are at most a fixed $D$.
The argument gives existence of these constants and covers factors of the complete coordinate lifts.
It leaves the unrestricted Mahler measure problem and the extension to general mixed couplings open.
This finding makes no Claim adoption or Task decision.

### Coordinate lifts and the choice of a base

The recurrence gives $C_d(T(z))=T(z^d)$ by induction, with leading monomial $X^d$ and no degree $d-1$ term for $d\ge2$.
The replacement in the quotient decreases total degree even at $d_i=2$.
For two distinct reducible indices the two designated powers can be replaced in either order to give the same product before further reduction.
Induction makes the reduction unique, and choosing a designated power first shows that it kills the entire relation ideal.
It fixes the reduced monomials, giving the asserted free basis.

Evaluation at any solution is a nonzero common left eigenvector for the multiplication matrices.
Their simultaneous triangular form gives a solution at each diagonal position because the defining relations hold as matrix identities.
Thus the lift of the characteristic polynomial is a product of the quadratics $Z^2-x_iZ+1$ over the diagonal list.
Repeated projections, nilpotents and double roots at $\pm1$ preserve this argument.
Both lifts are algebraic integers and mutual inverses.

A common splitting field gives uniform conjugate weights after restriction to each coordinate.
The signed mean log modulus of a unit is zero, so inversion preserves $h$ and $H$, as does multiplication by torsion, and a power scales both by the absolute exponent.
Kronecker gives positivity at nontorsion lifts.
At the maximizing embedding the left side of (1) has modulus at least $e^R-e^{-R}$ and each neighboring trace has modulus at most $2e^{R/2}$.
The quadratic in (4) has value $A^2+5A+4$ at $A+5$ and increases thereafter.
This bounds all base coordinates and their inverses, and bounds every allowed digit trace by $2e^{R_A}$.

In a sequence violating the ratio bound, $d_0h(z_0)\le R_A h(z_0)/H(z_0)$ tends to zero.
Within a cycle the minimum ratio exists on the nonempty set of nontorsion vertices and a tie can be resolved by largest $H$.
For (3) small central height suffices since $d_0\le D$.
Finiteness of the possible integer shifts and successive extraction at the countably many signed positions give the stated diagonal choice.
Every fixed finite segment then has the required stabilized data up to its first diverging degree.

The tuple height is bounded by the sum of the individual heights in each of the fixed dimensions used here.
Bil97, Theorem 5.1, puts sufficiently small points of any one proper Laurent zero set on finitely many contained torsion translates, also when the complement is empty.
A lower dimensional torus has an integer dependence among the restricted coordinate characters, so one fixed nontrivial monomial would be torsion on infinitely many base points.
This is impossible for $z_0$ alone and would require $k d_0+l=0$ infinitely often for a fixed nonzero pair in the diverging case.
The changing relation $w=u^{d_0}$ causes no fixed relation.

### The two recurrences and the determinant

Every simultaneous embedding extends to the splitting field of the finite cycle.
Thus (5) holds on the limit set at every fixed genuine step, including returns to a previous vertex, coincidences of opposite positions and periods three and four.
If the degree diverges at a position, (4) forces its lift moduli uniformly to one.
The limiting trace lies in $[-2,2]$, where all subsequent artificial steps stay.
No separate choice of conjugates for the two directions is needed.

If both first neighbors are terminal, their heights tend to zero and the fixed three-variable equation admits the same application of Bil97.
The output $z_0^{d_0}$ has a nonconstant character on any torsion translate in that equation passing through the given point, since the output is nontorsion.
Its character differs from its inverse and from the constant character.
After collecting all coincident terms, at least one signed neighboring character must match it.
That neighbor differs from the corresponding power $z_0^{\pm d_0}$ by torsion and has the same ratio with $H$ multiplied by $d_0>1$.
This contradicts the tie rule even when the underlying traces coincide.

Each direction represents every $l$ by successive division in its own radices.
The leading signs of the first neighbors propagate by powers, giving the normalization $(-1)^l$ on the minus side.
Omitting zero digits avoids factors $C_0=2$.
For $l>0$ the product has at most $1+\log_2 l$ bounded factors even for rapidly growing, unrelated radices.
Induction bounds each absolute base exponent at step $j$ by $E D_{\pm,j}$ and hence by $El$ in (6).
Only powers of the initial top parts reach full weight, since the preceding trace has strictly lower weight at every step.
The two top forms are therefore $Y^l$ and $(Y-w^E)^l$, independent of $u$.
These identities hold before restriction to the limit set, even if the two orbits fold together there.

For $T=|X_j|$ large with $|X_{j-1}|\le T$, the next modulus is at least $T^2-3T-A>T$ by the larger lift estimate.
Both sides start in this region for sufficiently large $|Y|$ on the base torus.
All zeros of a positive digit polynomial $C_h$ are traces of solutions of $z^{2h}=-1$, so no digit vanishes along this escape.
The common root bound gives the coefficient bounds used in the determinant.

The highest $k$ powers of $Y$ cancel by duplicate columns.
At $Y^{n-k}$ the top $w$ coefficient comes from the binomial columns alone.
Their leading factors $1/j!$ cancel the factorials of the node differences, leaving absolute value $m^{k(k+1)/2}$ with no other $u$ term at this exponent.
The coefficient columns in the norm estimate contribute at most a constant times $n^{k(k-1)/2}$ since their indices range from zero to $k-1$.
With $k$ fixed, normalization gives $O(m^{2C-k})$, strictly below one for sufficiently large fixed $m$, and degree $k(m-1)>0$.
C1021 v3 permits complex coefficients in this normalized polynomial.
The separate monic family $P_{+,l}$ is integral and meets both growth conditions there.

### Applicability of the equation over the torus

I checked the proof of the criterion in C1021 v3 as well as its hypotheses here.
For each fixed list the common automorphism makes each row marginal uniform, so vanishing unit heights give simultaneous concentration by a union bound.
The change of columns with the small polynomial is triangular of determinant one at each row set.
The negative term of order $nq$ dominates $\log(n!)$ before testing the fixed list along the sequence.
The original nonzero minor would have nonnegative mean log modulus by integrality.
When rank drops, the unique dependence on independent columns is rational by Galois invariance.
For a reduced minor ratio $a/b=U/V$, Bézout makes $V/b$ a nonzero algebraic integer.
Some conjugate has modulus at least one, bounding both $|a|$ and $b$ by the fixed minor bounds.
This yields a fixed relation, and base avoidance and primitive factorization give one positive degree factor and eventual full rank for each fixed list independent modulo that factor.

In the coefficient argument the extra width $T$ at a lower level absorbs exponent shifts up to $2T/3$.
Coordinate extremes add in a product, which gives the full relation basis by descending degree.
The primitive factor stays nonzero modulo every prime even if its top coefficient disappears, so its distinct monomial multiples remain independent and the maximal minors have gcd one.
The residual at each top block is $aU$ with last coefficient of $U$ equal to one.
The iterated root formula and orthogonality bound its coefficient norm below by $\exp m(a)$.
The block volume estimate and complementary minors then give an integral quotient $\Delta/D_R$ and force $m(a)=0$ since $s/n=O(1/q)$ and $\log m=O(\log q)$.
Here the tuple limit is taken separately at each fixed size.

A missing regular root would give a smooth local quotient whose product with a cutoff vanishes on the extracted limit set.
The Fourier truncations of this product have arbitrarily fast polynomial decay there.
The spaced translations occupy a fixed positive fraction of the columns, and absolute summability keeps their Hermitian block bounded below by half the positive diagonal.
The resulting determinant lower bound contradicts the arbitrarily large negative multiple of $n\log m$ available from the truncations.
The regular fiber bounds thus extend to the coefficient inequalities by density.
If the leading coefficient had positive width, equality of both extreme section means would put its section roots on the circle, forcing a common nonzero root of all coefficients on almost every section.
Primitive division and a cleared Bézout identity exclude this.
Division by the resulting signed monomial preserves integrality, and disk comparison and closedness include every exceptional root with collisions allowed.
Consequently the same fixed monic equation holds on an actual subsequence and all its torus roots satisfy the required bounds in both directions.

### Leading values, multiplicities and the coefficient test

The substitution $w=v^{-b}$ clears all negative powers in $v^{rs}F(v^{-s}U)$.
The monic equation for the other direction follows by replacing $U$ by $v^sS-U$ and multiplying by $(-1)^r$.
If there are no lower nonzero coefficients, the only bound defining $q$ is $E$.
In the two-variable case the required degree and discriminant exclusions discard finitely many $u$, since the original polynomial is separable in characteristic zero.
A maximizing coefficient survives at zero for $q>E$ and gives a nonzero leading root, and the paired sum gives one for $q=E$.

The scaled recurrence is polynomial since $s_{j-1}\le s_j/2$.
The power sums of its values over the roots are symmetric polynomials and have boundary bound $rB^k$.
The disk maximum principle gives this bound inside.
In their generating function, repeated equal nonzero values add identical poles with positive multiplicities.
Hence every scaled value has modulus at most $B$, simultaneously for all steps.

Write $t=|v|$ and $e_j=\rho_j-s_j\log(1/t)$.
When $e_j\ge0$, division of the lower estimate for $\exp(\rho_{j+1})$ by $\exp(d_j\rho_j)$ loses at most
$$
t^{2d_js_j}+(B+A)t^{d_js_j-s_{j-1}}+t^{d_js_j}
\le (B+A+2)t^{3s_j/2}.
$$
This includes the first trace and the case $d_j=2$.
Thus $e_{j+1}\ge d_j e_j-C_1t^{3s_j/2}$ uniformly for small $t$.
Above twice the error the excess would grow by a factor at least $3/2$ forever, contradicting $e_j\le\log(B+1)$.
The two reciprocal terms then give (9), with the smaller term at the upper comparison value contributing at most $t^{2s_j}$.

After factoring out the full multiplicity at zero in the limiting equation, the nonzero constant coefficient has modulus at most one on the parameter circle by continuity.
Its integer coefficients have squared sum at most one, so it is a signed Laurent monomial, or $\pm1$ in the one-variable case.
The product forces every nonzero leading root to have modulus one.
For an isolated group the contour integral of the logarithmic derivative weighted by $Y_j$, divided by $2\pi i$, sums all values with multiplicity.
Uniform separation on the contour gives a holomorphic sum, even before any branches are known to be simple.
Its mean is the group size times $c_j$, yielding (10) by expansion of the squares.

For fixed generic parameters the discriminant has finite order $L$ at zero.
Bounded root distances give separation at least a constant times $t^{L/2}$ on the punctured disk.
Within a nonzero group the divided difference of the step polynomial tends to $(s_j/s)c^{s_j/s-1}\ne0$.
Choose $j$ with $3s_j/4>L/2$ before letting $t$ decrease.
At an angle where the sum of the squared deviations is at most its mean, two roots in that group would violate separation.
This argument allows different groups to have the same later power.
Each nonzero group is simple, so the squared mean bound now gives the Taylor order $3s_j/4$ on its branch.

Writing $d=d_1$, the missing penultimate Chebyshev term and $s_1\le s_2/2$ give $Y_3-Y_2^{d_2}=O(t^{3s_2/2})$.
Since $3s_3/4\ge3s_2/2$, the nonzero derivative at $c^d$ gives $Y_2-c^d=O(t^{3ds/2})$.
Comparing with $c+c^{-1}v^{2s}$ in the scaled first step leaves the correction in (11) and errors bounded by a constant times
$$
t^{3ds/2}+t^{ds-s_0+2s}+t^{2ds-2s_0}.
$$
Every exponent exceeds $ds$, including $d=2$ and $s_0=s/2$.
On a first terminal side, comparison through $C_{2^{j-1}}$ at arbitrarily large fixed $j$ gives error $O(t^{3s_j/4})$ to any required order.

For $q>E$ the opposite leading values sum to zero and (11) cannot produce the term of order $s-bE$.
For $q=E$ take $b=1$.
Two nonzero leading values summing to one must be the conjugate sixth roots $\exp(\pm i\pi/3)$.
Their reciprocal terms sum to $v^{2s}$ and no correction reaches order $s$, forcing $a_0=0$.
At the smallest genuine first degree $d$, the coefficient from $x$ is $c^{1-d}/d$ on one contributing side or $2\cos((1-d)\pi/3)/d$ for tied degrees.
Neither vanishes for integer $d$.
In the two-variable case this comparison uses the coefficient of $u$ and is unaffected by the fixed shifts.
Each possible sixth root persists identically if it occurs at infinitely many parameters, by Laurent polynomial identity.
Finite exceptions can be discarded in this generic comparison.

Each remaining pair consists of zero and one.
If a genuine side carries one, simplicity gives the limiting polynomial $U^{r-1}(U-1)$ on that side.
In the two-variable case occurrence for infinitely many $u$ forces this identity coefficient by coefficient, and any finite exceptional set can be excluded.
The derivative at one is exactly one, so successive Taylor coefficients lie in $\mathbb Z$ or $\mathbb Z[u^{\pm1}]$ by coefficient comparison before specialization.
After subtracting $1+v^{2s}$, (11) requires $1/d$ at $v^{ds-1}$ in the first case or at $uv^{ds}$ in the second.
Even when $d=2$ the subtracted reciprocal term cannot change this coefficient.
This contradicts integrality.

### Return to the cycle and source scope

With two first terminal neighbors already excluded, exactly one direction must be terminal at its first step.
Every root now has leading value one in that direction, so simplicity gives $r=1$.
The terminal trace is therefore a Laurent polynomial with top term $w^E$.
Reality on the circle forces the coefficient at $-E$ to be one and excludes frequencies below $-E$.
After subtracting $T(w^E)$, the signed differences at the $2E$ alternating points are nonpositive and have zero sum by orthogonality.
Multiplying by $w^{E-1}$ gives degree at most $2E-2$, hence vanishing identically, also for $E=1$.
The Laurent identity extends to the actual subsequence, where the neighboring lift is $z_0^{\pm d_0}$.
This contradicts maximal $H$ among the minimum ratios.
For bounded powers no first terminal position exists, giving the separate contradiction for (3).

A nontorsion unit has degree $e>1$ and monic noncyclotomic minimal polynomial.
Dim19 v1, Theorem 1, gives $H\ge\log(\operatorname{house})\ge(\log 2)/(4e)$.
The natural logarithmic root formula includes the leading coefficient, which has modulus one here.
Thus $m(p)=eh\ge c_A(\log 2)/4$ for each such irreducible factor, irrespective of how many other factors survive cancellation.

I found the local source evidence sufficient for these uses and accepted the external statements within the recorded editions and scopes.
In particular I used Bil97, published pp. 465 and 474–475, for the tuple height, finiteness and positive infimum, and the Dim19 statement recorded under Smy08 for the house.
The one-variable sum follows from centered Jensen in Hay59 with circle zeros allowed, and Tonelli on the two log parts suffices for the iterated integrals.
I did not re-audit the original source proofs.
The pre-assessment bodies of C1021 v1, C1021 v3 and C1020 v4 match the hashes in their respective selected reviews.
I used the prior findings to check input scope after my own examination.
The character comparison requires no finite-sum height theorem from C853 and the contour calculation requires no angular estimate from C1020.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1021 v4 context](../../claims/Yin_C_G1021_v4.md#origin) | I checked the change from the earlier character test to arbitrary degrees in the additive equations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1021_v4.md#statement) | I checked (1) through (3), the quantifiers, the choice of lift and the distinction between height and total measure. |
| [Finding](#finding) | [Central vertex](../../claims/Yin_C_G1021_v4.md#base) | I checked the integral quotient, (4), tie selection, both bases and eventual avoidance of fixed relations. |
| [Finding](#finding) | [Two directions](../../claims/Yin_C_G1021_v4.md#stops) | I checked (5), periodic coincidences, limits at diverging degrees and the case of two first terminal neighbors. |
| [Finding](#finding) | [Digit polynomials](../../claims/Yin_C_G1021_v4.md#digits) | I checked (6), the two independent expansions, signs, growth, weights, exponents and the escape bound. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1021_v4.md#elimination) | I checked the cancellations, coefficient in (7), strict norm bound and both polynomial hypotheses of the criterion. |
| [Finding](#finding) | [Torus restriction](../../claims/Yin_C_G1021_v4.md#branches) | I checked the hypotheses for (8), every root on the full torus and the permitted terminal conventions. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_G1021_v4.md#infinity) | I checked the polynomial scaling, uniform disk bound, propagation of excess and (9). |
| [Finding](#finding) | [Leading values](../../claims/Yin_C_G1021_v4.md#unit) | I checked the integral product, contour means, (10) and the discriminant argument for simplicity. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G1021_v4.md#comparison) | I checked (11), both possible scales, tied degrees, the Taylor coefficient obstruction and the terminal identity. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G1021_v4.md#conclusion) | I checked the exact specialization, both contradictions and the measure bound at the degree of the selected factor. |
| [Finding](#finding) | [C1021 v1 reduction](../../claims/Yin_C_G1021_v1.md#basis) | I checked the degree descent, quotient basis and reciprocal lift with multiplicity for the present replacements. |
| [Finding](#finding) | [C1021 v1 norms](../../claims/Yin_C_G1021_v1.md#height) | I checked the embedding weights and scaling under powers, inversion and torsion. |
| [Finding](#finding) | [C1021 v1 character test](../../claims/Yin_C_G1021_v1.md#characters) | I compared the additive propagation argument with the two-terminal case including a constant character. |
| [Finding](#finding) | [C853 v1](../../claims/Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | I used only restriction of characters and linear independence of distinct Laurent monomials. |
| [Finding](#finding) | [C1021 v3 criterion](../../claims/Yin_C_G1021_v3.md#statement) | I matched the units, integral neighbor, bounds, genericity and conditions (1) and (2) to conclusion (3). |
| [Finding](#finding) | [C1021 v3 conjugates](../../claims/Yin_C_G1021_v3.md#conjugates) | I checked simultaneous row estimates and finiteness of rational dependence coefficients. |
| [Finding](#finding) | [C1021 v3 relation](../../claims/Yin_C_G1021_v3.md#relation) | I checked the triangular change, factor choice and eventual rank modulo that factor. |
| [Finding](#finding) | [C1021 v3 index](../../claims/Yin_C_G1021_v3.md#index) | I checked integral relations, complementary minors and vanishing of the leading measure. |
| [Finding](#finding) | [C1021 v3 regular roots](../../claims/Yin_C_G1021_v3.md#branches) | I checked the missing branch test on the extracted subsequence, including the Fourier and determinant bounds. |
| [Finding](#finding) | [C1021 v3 monicity](../../claims/Yin_C_G1021_v3.md#monic) | I checked removal of the leading monomial and passage to all exceptional fibers. |
| [Finding](#finding) | [C1020 v4](../../claims/Yin_C_G1020_v4.md#motion) | I checked the local contour calculation and its use for the sum over an isolated group. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure and natural logarithms for the total measure. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, multiplicities and boundary zeros in the local deduction. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked degree normalization, unit heights and Kronecker’s criterion. |
| [Finding](#finding) | [Dim19 through Smy08](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the recorded v1 Theorem 1 for a monic irreducible noncyclotomic polynomial of degree above one. |
| [Finding](#finding) | [Mil22 fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and the action on all conjugates. |
| [Finding](#finding) | [Mil22 symmetry](../literature/Mil22/readme.md#symmetric) | I checked the polynomial power sums via Theorem 5.36 over a coefficient ring. |
| [Finding](#finding) | [Bil97 height](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the upper bound by the sum of the component heights in dimensions one through three. |
| [Finding](#finding) | [Bil97 translates](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | I checked both parts of Theorem 5.1 for the fixed base zero sets and the fixed three-coordinate equation. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 at multiplicity one and the factorials of the binomial columns. |
| [Finding](#finding) | [Sha23 disks](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary comparison for the scaled roots, the contours and exceptional fibers. |
| [Finding](#finding) | [Sha23 maximum](../literature/Sha23/readme.md#polynomials) | I checked the closed disk application to each polynomial power sum. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked primitive divisibility and localization in the proof of C1021 v3. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula after monomial removal, including boundary zeros. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | I checked both integration orders through Theorem 1.7.15 for the section argument in C1021 v3. |
| [Finding](#finding) | [C1021 v1 decision](../../claims/Yin_C_G1021_v1.md#decision-cycle-factors) | I checked the selected reduction and height passages independently of the earlier degree threshold. |
| [Finding](#finding) | [C1021 v3 decision](../../claims/Yin_C_G1021_v3.md#decision-all-fibers) | I checked the selection of all five proof sections for the fixed equation and the fiber conclusion. |
| [Finding](#finding) | [C1020 v4 decision](../../claims/Yin_C_G1020_v4.md#decision-conjugate-angles) | I checked the selected location of the local contour calculation. |
| [Finding](#finding) | [R3129](Yin_R_G3129_v1.md#finding) | I checked the prior scope for the integral basis, unit norms, additive characters and house statement. |
| [Finding](#finding) | [R3143](Yin_R_G3143_v1.md#finding) | I checked the coverage of the exact criterion, its integral leading coefficient and exceptional fibers. |
| [Finding](#finding) | [R3144](Yin_R_G3144_v1.md#finding) | I checked the identified proof bytes and the common subsequence for all limiting fibers. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I checked the scope of the simple root integral and persistence of disk counts. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I checked the scope of the contour formula for the squarefree product. |
| [Finding](#finding) | [R394](Yin_R_G0394_v1.md#finite-sum-application-independent-finding) | I compared the character restriction with the earlier argument requiring distinct input characters. |
