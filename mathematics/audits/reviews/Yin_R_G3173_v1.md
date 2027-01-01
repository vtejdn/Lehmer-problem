---
author: Yin
---

# Independent review of exact local precision on a signed cyclic grid

## Finding

I found no mathematical gap in the full conditional argument of C931 v6, including the upper bound for unrestricted errors at every rational place.
The lower constructions give all strictly smaller positive rates at sufficiently small fixed height and at every fixed positive height for lists avoiding primes dividing $N$.
The scope leaves endpoint attainment and the general fixed-height question at primes dividing $N$ undecided.

I performed this initial review at 2027-01-01T05:02 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G0931_v6.md` with SHA-256 `CACC66BBB8BB83378090942C75DABF93DD39B3DB520B9D51A1B18F9A35A7B9C3`.
I formed my first findings from its mathematical body and the cited mathematical inputs before consulting assessment decisions or source audit findings.
I then checked the relevant decisions, the remaining cited proof passages and the source evidence at the interfaces below.
The decisions appended to C931 v2 and C928 v29 during the review preserved the mathematical bodies I had read.
I relied on no previous project proof verdict or author defense.
C931 v5 receives credit for the prior construction only.

### The two changes of basis and the price

Write $S_\epsilon$ for signed multiplication by $z$ and $D_\rho e_j=\rho^j e_j$.
In $D_\rho S_\epsilon D_\rho^{-1}$ the wrap multiplier is $\epsilon\rho^{1-N}=\rho$, so the result is $\rho S$ for either sign.
The remaining input multiplier $\rho^{-i}$ cancels the factor on the controlled shift.
These diagonal maps preserve both entry norms on the entire four-leg space.
With the positive exponent in $U$, the relation $US=\operatorname{diag}(\zeta^t)U$ yields the phase $\zeta^{it}b_t$.
Fourier transformation on the first register then sends frequency $r$ to $r-t$.
The determinant of integral multiplication gives $R$ in absolute value, and each of the $N^2$ columns contains one signed permutation of the coefficient vector.
Thus the two norms are $NC$ and $|c|_p$.
Parseval on the twisted coefficients and $c^N\mid R$ give the nonnegativity in (3).

I checked the exact use of C931 v2 separately from its restriction on approximants.
The weights $b_t$ are invertible on a single leg.
Two exact phases with separate coordinate changes implement $(x,y)\mapsto(y,x+y)$ and hence a weighted swap after transforming the opposite pair.
The opposite wires can read and remove the weight at their intersection, so the normalized price at $p,r,-r,-p$ is four for nonparallel unit vectors $p,r$.
The movement bound limits each external supporting vector to length one after normalization by $\log q$.
The four projections therefore saturate, and the contraction inequality for all placements lifts them by separation to the two phases with opposite internal components.
Grouping either matched pair bounds the resulting three-site price by the triangle semiperimeter via rank at most $q$.
The partial sums of its supporting triple lie in a disk of radius $1/2$ by the edge description of that semiperimeter.
The two internal vectors lie in the disk centered at $p/2$ and have midpoint $(p+r)/2$ on the boundary, forcing equality.
Subtracting the copying costs to the two distant input positions leaves half the sum of the two vertical and two crossed lengths on choosing the crossed directions.
This gives $(L+D)\log N$, with the reverse inequality given by the two triangles.

### The boundary calculation

For the vertex matrix with rows $(-1,-1),(0,-1)$ the inverse transpose has rows $(-1,0),(1,-1)$.
Thus ports $3,4$ carrying $u,w$ give $1,2$ carrying $-u,u-w$, and ports $2,4$ recover $u$ by addition.
For the cell, shifting the second input by $h$ gives $(r-t-h,t+h)$ before the two output corrections.
They restore $(r-t,t)$ and leave the weight evaluated at $t+h$.
Conjugating a translation or character multiplication exchanges these two kinds of maps up to signs of the parameters.
All corrections in physical coordinates have unit entries on their permutation support, including above primes dividing $N$.

There are $d$ free ports of each type and vertical evaluation is a bijection on $2d$ registers with one nonzero path per input.
For cell inputs $12$, the required projection gaps to port $3$ are $L\eta$ and $\xi+L\eta$, and port $4$ needs only the vertical gap from $2$.
For inputs $34$ the corresponding gaps to $1$ are $-L\eta$ and $\xi-L\eta$, and $4$ determines $2$.
For inputs $13$, both right ports are lower in projection by at least $-\xi-L|\eta|$, and the identity $r-(r-t)=t$ recovers the second label after accounting for the known translations.
All these gaps are positive in the indicated chambers.
The complementary vertex inputs $34,12,24$ therefore determine every tuple by decreasing projection, with translations changing only known constants.
The support and each full projected alphabet have the same size $q^{2d}$, so injectivity suffices.
As a finite cross-check, I propagated the linear parts over the integers and found determinants of absolute value one for all three boundary projections for $1\le s\le8$.

I checked the extension of C928 v29 (9)–(10) to the nonzero weights here.
The first coefficient extraction for $r$ readers needs degree at most $2r(q-1)$.
The successive total weights on the surviving supports are $(g-h)^2$ and $\sum_{j=2}^r(v_j-v_1)^2$ in the copying notation.
Interpolation on powers costs only logarithmically in the power for each specialization, and the returned diagonal subtracts the old width cost.
Applying the whole construction to words removes the constant size factor.
A full tuple at one pole permits insertion of its coefficient once and a determining tuple at one outer pole permits multiplication by its reciprocal.
The width increments telescope, and the limiting support function differences are bounded by the largest pole norm plus the largest leg position norm.
This verifies the projection integral for the exact array without any copying assumption on errors.
After subtracting connected ports, the integrated linear terms in the vertex and center positions vanish.
The remaining support function is $m\max(L\eta,-L\eta,-\xi)$, giving $m(L+D)\log q$ in the segment-length normalization.
Local contraction supplies the matching upper bound.

### Simultaneous choices and the arithmetic comparison

Conditioning on the first input operations fixes the arguments of every exact path before the compensating shifts.
For one boundary input and one place the $km$ shifted letters are independent uniform draws.
The centered exponential moment bound works on both tails, including constant lists, with a common positive exponent on the fixed finite set $\mathcal S$.
The union bound $2|\mathcal S|\exp(k(2d\log N-\gamma m))$ tends to zero uniformly in $k\ge1$.
Dependence between different paths or places is harmless.

For the Euclidean error estimate one conditions instead on all compensating shifts.
The input correction of the second modification then belongs on the right of the error matrix inside $W$, with its two output corrections on the left.
The first operations remain independent on the far right.
Averaging the two characters annihilates each off-diagonal entry of $W^*W$ on the pair of registers, since distinct pairs differ in at least one component.
Averaging the two translations gives the scalar $\|E\|_u^2/q^2$ even for an error with arbitrary unmatched entries.
Tensoring with the identity on the other registers and conditioning successively multiplies the initial squared norm $q^{2d}$ by this scalar for each cell.
At a finite place every summand of the contraction is bounded by the product of the cell bounds, which also bounds the sum.
The two failure probabilities together are below one, giving one set of modifications for the exact array and the error.

The internal Fourier changes cancel.
At infinity the forward and inverse scalar normalizations cancel, leaving the term $d\log q$ from the number of entries.
At a finite place either direction uses just $2d$ inverse transforms of entry norm $|N|_u^{-k}$.
Outside $\mathcal S$ both changes are integral and the exact nonzero weights are units.
Above each rational place the weights $n_u$ sum to one, with ramification included and complex pairs counted twice.
Since $\mu_u=N^{-1}\log|R|_v$, the rational product formula gives $\sum_u n_u\mu_u=0$.
The total finite inverse cost is $2dk\log N$, giving the coefficient three in (12).

For $\eta=a-A_v>0$, (7) gives the error factor $q^{\chi_u}e^{k(\mu_u-\eta)}$ in (13) on the original norm scale.
The ratio in (15) is bounded by $2\exp(-km(\eta-\tau)+2dk\log N)$.
The stated order of choices gives the required decay and $h(B)<n_u km\eta/8$ even for small $n_u$.
Each term remaining after removing the all-error term saves at least one cell discount up to a bounded cost at fixed $s,L$.
The ordinary sum costs for the mixed terms and for $2^j$ words contribute respectively a constant and a constant times $j$, independent of $k$.
A zero all-error term would already contradict (9).
Otherwise the discarded words contain more than $j/2$ errors and their relative norm is at most $4^j e^{-jkm\eta/4}$.
One can fix an available $k$ large enough for positive price saving and $n_u(km\eta/4-\log4)>h(B)$ before varying $j$.
This contradicts precisely the assumed one-place implication on a fixed nonzero $F$-tensor.

### Rational realization

After collapse, the common map stacking $S_\epsilon^j$ has Gram matrix $NI$ and first block $I$.
Subtracting the appropriate signed shifts of that block from the others is invertible integrally at every prime.
The rank is $N$, with mean log singular value $\mu_\infty+\frac12\log N$ at infinity and mean log elementary divisor modulus $\mu_u$ at a finite place.
The remaining $\frac12\log N$ in the infinite threshold comes from the Euclidean norm over words.
I checked the matrix construction in C928 v29 with base field $\mathbb Q$ and distance one.
The entropy cutoff gives the rank budget by polynomially many types with exponentially smaller counts than the budget, and the discarded maximum uses half the entropy only at infinity.
As the discount decreases, the feasible entropy sets shrink to the uniform vector.
Strict slack permits one common discount, rational approximation of the two real rank factors and the integral pivot construction over $\mathbb Q$ at finite primes.
The four movements cost at most $2Lk\log N$, which consumes less than half the total saving $k\delta_0$ for the stated small heights.

For fixed height the conjugation on the second register is isometric at infinity and above $p\nmid N$.
The omitted columns have at most $q^2$ entries and the retained column count saves $\gamma k$ in log size on one of the triangles.
The four external maps and one center map act on rational shared labels.
The coordinate projection fixing $\mathbb Q_v$ has a bound independent of $k$ by compactness of the coefficient unit sphere and linear independence.
Expansion by whole maps gives at most $[F_u:\mathbb Q_v]^5$ terms, each with a scalar given by projecting the product of five basis elements.
Only the resulting rational realizations need a price estimate.
For each fixed $k$ continuity permits rational approximation of all local maps and scalars to the required total tolerance, with no uniform bound on their coefficients.
The constant norm loss fits inside the slack $a'_v-a_v$, and the ordinary sum costs a bounded amount at fixed placement.
Taking the minimum surviving discount works for the finite list with separate arrays.

### Sums and controls

The only possible positive finite contributions come from $R/c^N$, so the finite sum is $\log R/N-\log c$ and the total is $\log(C/c)$.
The empty list accounts for zero.
For example at $N=2$ the polynomial $1+3z$ gives $R=8,10$ on the positive and negative grids respectively, with $A_2$ equal to $3\log(2)/2$ and $\log(2)/2$.
The polynomial $1+2z$ gives zero at two on both signs, and a single nonzero monomial gives zero everywhere after removing content.
I also checked both signs by exact integer determinants for $2\le N\le6$ and every coefficient vector in $\{-2,-1,0,1,2\}^N$ with $R\ne0$.
All satisfied $c^N\mid R$ and $R^2\le(C^2)^N$.
These finite tests supplement the general proof.

I checked the common prime and the moving seed in C147 v64 for $h=K,9K$.
Minimal rational blocks of at most six terms have ratio orders dividing $30$ by the prime-power grouping and the prime cyclotomic relation in C262 v2.
Rank below two would give a one-parameter family excluded by the fixed-$Y$ test or specialization to $Y=1$.
Two independent differences therefore bound the orders by $120(h+1)$.
A prime divisor of the indicated cyclotomic value can be forced beyond the cutoff and congruent to one for both moduli.
This reduces torsion to the golden seed, where the conjugation identities give $\varphi(r)\le8$, hence $r\le128$ and $x^h=1$, contrary to $-2x\ne0$.
For the multinacci seed the strict concavity test excludes a second exterior root, and the endpoint calculation excludes circle roots.
In the reciprocal parent the circle comparison for $0<t<1$ and passage to the limit leave at most one exterior root.
The signs at $\theta_{\ell+1}$ and $2$ supply it, and division by $\Phi_\ell$ leaves a torsion-free monic quotient with unit constant term.
Kronecker then forces irreducibility.
Both exterior roots tend to two, and the additional cyclotomic factors have zero logarithmic measure and cannot vanish on a dyadic grid.

The coefficient strings give $6h+4$ before padding.
The adjacent overlap contributes $2\cdot4(-4)$ to $7(6K+4)$, giving $42K-4$ at the same degree as $A$.
The ratio in (5) follows since both contents are one.
The six-term identity has coefficient length eight, and the denominator products are two on the negative grid and $N$ after omitting one on the positive grid, where $|A(1)|=2$.
Thus $R_A\le8^N$.
The common divisor bound $384$ implies that the reduced numerator $u$ tends to infinity.
Equality of the infinite thresholds would force $u^{N/2}\mid R_A$, impossible once $u>64$ uniformly over the allowed even grid lengths.

### Source scope and limits

The cited inputs suffice for this conditional conclusion.
I compared the one-place assumption with Paper I, pp. 14–15, and checked the exact projection construction against the setup on p. 22 and Lemma 7.1 on pp. 23–26 of Ope26j.
The lemma in that preprint uses signed entries and an approximation hypothesis.
The weighted exact use here follows from the local proof in C928 v29 and the reversible coefficient operations above.
I accepted the stated finite-dimensional singular value decomposition and the standard valuation, degree, Kronecker and Jensen inputs at the indicated scopes.
I did not re-audit the original proofs of these standard theorems or establish simultaneous existence of the assumed price laws.
The total logarithmic measure includes the leading coefficient and all roots with multiplicity.
The controls tend to $\log 2$, and the finite precision sum still depends on the resultant.
This finding covers the intermediate claim only and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v6 scope](../../claims/Yin_C_G0931_v6.md#origin) | I distinguished the attributed square idea and the coordinate comparison from the proof supplied here. |
| [Finding](#finding) | [C931 v6 statement](../../claims/Yin_C_G0931_v6.md#statement) | I checked (1)–(5), all hypotheses, separate arrays, common powers and discounts, and the two height ranges. |
| [Finding](#finding) | [Signed action](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked both twists, the two Fourier actions, the determinant and the norms in (6)–(7). |
| [Finding](#finding) | [Boundary price](../../claims/Yin_C_G0931_v6.md#square) | I checked the register counts, both modifications, dual vertex, three determining projections and weighted identity (9). |
| [Finding](#finding) | [Boundary height](../../claims/Yin_C_G0931_v6.md#balance) | I checked simultaneous uniform concentration, inverse costs and the product formula in (10)–(12). |
| [Finding](#finding) | [Unrestricted errors](../../claims/Yin_C_G0931_v6.md#error) | I checked (13)–(15), the two conditional estimates, mixed terms, freezing and the one-place contradiction. |
| [Finding](#finding) | [Small heights](../../claims/Yin_C_G0931_v6.md#attain) | I checked collapse, rank, singular values, all finite elementary divisors and the cost of restoring the legs. |
| [Finding](#finding) | [Fixed heights](../../claims/Yin_C_G0931_v6.md#fixed) | I checked column selection, norm preservation and the five-map descent with strict slack. |
| [Finding](#finding) | [Sums and controls](../../claims/Yin_C_G0931_v6.md#controls) | I checked the two suprema, the common grids, (16), divisibility and the limit of the two measures. |
| [Finding](#finding) | [C931 v2 format](../../claims/Yin_C_G0931_v2.md#statement) | I identified the row and column legs and the matched scope of the earlier estimate. |
| [Finding](#finding) | [C931 v2 price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the single price, unrestricted one-place implication, wire movement, ordinary sums and triangle cost. |
| [Finding](#finding) | [C931 v2 crossing](../../claims/Yin_C_G0931_v2.md#grid) | I checked the exact price from the two opposite wires and the reversible weight. |
| [Finding](#finding) | [C931 v2 phases](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the exact two-phase composition in (6). |
| [Finding](#finding) | [C931 v2 exact price](../../claims/Yin_C_G0931_v2.md#forces) | I checked the supporting vectors, disk constraints and copying limit giving (9) for nonzero weights. |
| [Finding](#finding) | [C931 v2 retained columns](../../claims/Yin_C_G0931_v2.md#sharp) | I checked the tail count and the column restriction with trivial row weights. |
| [Finding](#finding) | [C928 v29 matrix rates](../../claims/Yin_C_G0928_v29.md#statement) | I used the two-site conclusion with rank equal to the grid order and distance one. |
| [Finding](#finding) | [C928 v29 local norms](../../claims/Yin_C_G0928_v29.md#norms) | I checked local weights, products, diagonal forms and exterior norms. |
| [Finding](#finding) | [C928 v29 rank budget](../../claims/Yin_C_G0928_v29.md#rates) | I checked the entropy cutoff and approximation over the rational base field. |
| [Finding](#finding) | [C928 v29 limiting threshold](../../claims/Yin_C_G0928_v29.md#limit) | I checked the uniform vector limit and compatibility of finitely many strict rates. |
| [Finding](#finding) | [C928 v29 width](../../claims/Yin_C_G0928_v29.md#axioms) | I checked the planar measure normalization and the price laws used by the projection argument. |
| [Finding](#finding) | [C928 v29 copying](../../claims/Yin_C_G0928_v29.md#copy) | I checked the two specializations and the returned diagonal on consistent support. |
| [Finding](#finding) | [C928 v29 projection integral](../../claims/Yin_C_G0928_v29.md#flux) | I checked (10), the pole construction, the bounded limit and the two uses of the coefficient. |
| [Finding](#finding) | [C931 v1 coordinate comparison](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the earlier change of evaluation outputs solely for context. |
| [Finding](#finding) | [C931 v1 triangles](../../claims/Yin_C_G0931_v1.md#prices) | I checked the placement and evaluation of the two shared indices. |
| [Finding](#finding) | [C931 v1 equal degrees](../../claims/Yin_C_G0931_v1.md#controls) | I checked the common prime parameters, padding, dyadic nonvanishing and (5)–(6). |
| [Finding](#finding) | [C147 v64 torsion](../../claims/Yin_C_G0147_v64.md#torsion) | I checked the six-term relation, rank and order estimate. |
| [Finding](#finding) | [C147 v64 Salem construction](../../claims/Yin_C_G0147_v64.md#salem) | I checked prime selection, torsion exclusion, the moving parent and the exterior root interval. |
| [Finding](#finding) | [C262 v2 minimal blocks](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the order bound for repeated roots with rational coefficients. |
| [Finding](#finding) | [C147 v26 seed](../../claims/Yin_C_G0147_v26.md#seed) | I checked the degree-two torsion bound and the Kronecker step. |
| [Finding](#finding) | [C21 v1 multinacci roots](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | I checked the root count and convergence to two. |
| [Finding](#finding) | [C933 v4 extension](../../claims/Yin_C_G0933_v4.md#weights) | I checked the degree factors in normalized place weights. |
| [Finding](#finding) | [C904 v313 product formula](../../claims/Yin_C_G0904_v313.md#places) | I checked compatibility of the valuation convention in C931 v2. |
| [Finding](#finding) | [Ope26af prescribed price](../literature/Ope26af/readme.md#price) | I checked the statement, local weights and field of definition at conditional scope. |
| [Finding](#finding) | [Paper I norms](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the movement and sum costs and the entire-array norms on p. 14. |
| [Finding](#finding) | [Paper I Theorem 2.2](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked (2.3)–(2.4) for a singleton at a fixed placement. |
| [Finding](#finding) | [Ope26j boundary geometry](../../literature/pdf/Ope26j.pdf#page=22) | I checked the directional normalization on p. 22 and the signed lemma and pole construction on pp. 23–26. |
| [Finding](#finding) | [Ope26j source scope](../literature/Ope26j/Yin_U001.md#ope26j-u001) | I checked the distinction between the earlier stability inspection and the exact local projection proof. |
| [Finding](#finding) | [Ope26o rectangle](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the algebraic swap and character price under the geometric hypotheses with logarithms converted to natural units. |
| [Finding](#finding) | [Ope26i copying](../literature/Ope26i/Yin_U001.md#shapes) | I checked the interpolation and specialization mechanism in Proposition 5.2. |
| [Finding](#finding) | [Ope26i support condition](../literature/Ope26i/readme.md#copying) | I checked the consistency requirement for copying an exact label. |
| [Finding](#finding) | [Axler 7.70](../../literature/pdf/Axl24--fourth.pdf#page=287) | I checked the orthonormal lists on printed p. 273 for the real collapsed matrix. |
| [Finding](#finding) | [BGH21 valuation](../literature/BGH21/Yin_U001.md#normalization) | I checked division of the ideal valuation by the ramification index. |
| [Finding](#finding) | [Stacks Tag 09E8](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum over all primes in a finite separable extension. |
| [Finding](#finding) | [Smy08 Kronecker convention](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the measure-one characterization for monic irreducible factors with nonzero constant term. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention. |
| [Finding](#finding) | [One-variable root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, multiplicities and unit-circle contributions. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary-zero scope for the Salem and cyclotomic factors. |
