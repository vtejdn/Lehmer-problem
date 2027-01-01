---
author: Yin
---

# Numerator primes and pair products for a signed binomial on strict records

## Finding

At 2027-01-01T20:28 UTC I found no unresolved mathematical gap in the full [C1036 v13 statement](../../claims/Yin_C_G1036_v13.md#statement) or its arguments at the stated hypotheses and accepted source scope.
The finding covers the working file with SHA-256 `85862C86F7C77C092BB7BFF0AE5847F014CDD1F57F5F21C0383FA0306EE5CEAB`.
It supports (1)–(7), the full-precision consequences, both tests with numerical or finite-field data and the separate lower limits for lifted orders and monomial interpolation.
The argument assumes a sequence of monic strict records whose positive total logarithmic Mahler measures tend to zero.
The restrictions on ordinary values additionally assume the displayed identities with $Y\to\infty$ and $b=o(Y)$.
The lifted-order conclusion uses only its own record, prime and order hypotheses.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I read the assignment, applicable rules, fixed candidate and mathematical portions of its cited inputs and formed initial findings before reading earlier assessments, source inspections or review findings.
I then checked the relevant decisions, the scalar-period passage following the older decision table, the source evidence and the applicable review coverage.
I received no proof-development dialogue or author defense.
I matched the tracked mathematical dependencies and their cited evidence to local revision `fe88bf32525f5681d2ba87e8424fb9c196d1f4b5`.
The three cited working passages of C1036 v12 explain the origin of the method.
I checked the estimates from v13 itself, independently of any assessment of v12.
C1028 v25 bounds a count and supplies no existence assertion.

### Records, finite losses and concentration

The leading coefficient enters the total logarithmic measure before division by the degree in the height.
After removing the monomial at zero, the centered Jensen formula counts interior zeros with multiplicity and allows logarithmic singularities at boundary zeros.
At the ceiling $\log 2$ the coefficient bounds give finiteness at each bounded degree, so $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations by additivity and nonnegativity on integer factors.
Eventually the nonzero constant coefficient has absolute value one, and Smyth's strict threshold gives reciprocity for this nontorsion algebraic integer.
If $L=\mathbb Q(\alpha^n)$ were proper in $K$, each fiber over an embedding of $L$ would have a common modulus.
The positive log contributions in that fiber add to the positive log contribution of $\gamma=N_{K/L}\alpha$.
Thus $m(P)=[L:\mathbb Q(\gamma)]m(P_\gamma)>0$, contradicting strict minimality since $\gamma$ has smaller degree.
This proves distinctness of the powered roots for every positive exponent, including all divisors used later.

The identity places $\beta$ in $K$, and every shift is a unit.
At $p\mid A$ the loss at index $i$ is exactly $(-v(\beta_i))_+$.
Its sum over $i$ is the negative of the minimum coefficient valuation of $N_{K/\mathbb Q}(1+\beta X)$, since scaling to a unit coefficient in each factor gives a nonzero product after reduction.
This rational polynomial gives the same sum at every extension of $p$, including when images of $\beta$ repeat.
The weights sum to one over $p$ and satisfy $\omega_v v(x)\log p=\operatorname{ord}_v(x)\log \mathrm N\mathfrak p_v/[E:\mathbb Q]$ for $v(p)=1$.
Averaging therefore gives $\sum_{p\mid A}D_p\log p\le b_f$.
At $p\mid B$ the inverse multiplier contributes at least $v_p(B)\log p$ to its height after summing over $v\mid p$.
Hence $\log B\le b=o(Y)$ and eventually $Y=\log|A|$.

The numerator valuations and integrality elsewhere give mean log modulus at least $Y-b_f$ for the binomial by the product formula.
The triangle bound gives at most $mh+\log 2$.
Averaging the shifted identity over inverse indices cancels the shift and gives $L_i$ as in v13.
For $w_i>Y$, the lower triangle bound gives $L_i\ge w_i+\log(1-e^{-2Y})$.
The positive parts of the two multiplier logarithms thus give the claimed overshoot bound, including the trivial case $w_i\le Y$.
Since $\mathbb E w_i=mh$, (2) follows and $\mathbb E|w_i-Y|\le 2b_\infty+2\eta_Y+b_f+\log 2=o(Y)$.
Since $T_i=w_i/(mh)$ and $mh\sim Y$, the triangle inequality gives $\mathbb E|T_i-1|=o(1)$.
This use of the first moment requires no second moment bound.
On units the raw squared norm is $d\sum_i u_i^2=4\mu^2\mathbb E T_i^2$, with lower bound $1/10$.
In the proposed lists $H/d=(\log d)/\sqrt d\to0$, so the smaller entries are eventually positive, the two deviations balance, and their mean absolute size is $4H/d$.
The two large entries alone contribute at least $8$ to the raw squared norm.
This verifies numerical compatibility only.

### Uniform bound on the exponent

For large $d$ a conjugate outside the inverse pair exists.
A torsion product with it would identify two distinct conjugates after raising to the torsion order.
For $N=2m$, the factorization at both signs gives a common ideal weight at least $Y-2b_f$ since the loss in a minimum is bounded by the sum of the two individual negative parts.
The loss for each conjugate is at most $b_f$ after summing over the finite places, with the same weights as in C933 v4.
The degree sum preserves the normalized minimum under extension.

On any subsequence with $N\ge d^{3/2}$, C933 v4 (1) applies with $\kappa=1/2$, $q=1$, $k=N$ and trivial twists.
In particular $0<dh=\mu\le1$ and all power degrees are preserved.
I checked the uniformity as the measure shrinks.
Voutier's Corollary 2 gives $Nh>2N/(d\log^3(3d))$, at least of order $N^{1/3}/\log^3(3N)$.
With a fixed coefficient field the compositum degree is $O(d^2)$, and the embedding determinant gives normalized log discriminant $O(1+\log N)$.
Thus the cost at $u=1/24$ is $O(N^{1/18}(1+\log N))=o(Nh)$.
The common weight can be compared in this field even when the splitting field is much larger.

In the fixed-curve argument a monomial equality puts the corresponding nontorsion unit in a field of degree $O_c(d)$ by power preservation, so its multiplied height diverges.
For a factor with a two-dimensional Newton polygon the edge specialization gives a nonzero polynomial divisible by the invertible variable, giving fiber dimension at most $s-1$.
The successive quotients give dimension at most $l(s-1)$ and the monomial surplus is $b+s-(s-1)a>0$ in the notation of v4.
Coprimality in the second variable excludes vanishing of the interpolant by the fixed monomial test.
The resulting triple radical has coefficient $(b+(s-1)m)/l<1$ against a height comparable to $Nh$.
This excludes each fixed curve for all sufficiently large $N$.
The four-term parametrization has the stated inverse on the open set with nonzero denominators and pair sum, so its homogeneous exceptional polynomial pulls back to a nonzero polynomial.
The orders $t,t,s,s$ give radical indicator at most $s+t-2\min(s,t)$, and the signed archimedean norm term survives in the lower height bound.
The upper limit of the common weight divided by $Nh$ is at most $2\varepsilon/(1+2\varepsilon)$ for every fixed $\varepsilon>0$.
Letting $\varepsilon$ decrease afterwards gives $o(Nh)=o(Y)$ since $Nh\sim2Y$.
This contradicts $Y-2b_f\sim Y$, proving the eventual exponent bound.

### Discriminants at all divisors and the shared deficit

The positive kernel in C147 v272 is a sum of nonnegative forms frequency by frequency.
At common depth $1/n$ the series converges absolutely for each finite list.
The diagonal costs at most $n\log(2n)$, and the ordered off-diagonal depth cost is at most $n$.
The linear terms from the maxima sum to zero by the unit constant term, and the ordered log distances give the log absolute discriminant.
This proves the quoted bound from C933 v231 for both the powered list and the possibly reducible pair polynomial.
For $r=m/q$ the radial term after multiplication by $q$ is exactly $(m/2)\mathbb E|u_i-u_j|$.
Conditional on the magnitudes, inverse pairing permits independent fair signs, with either sign at zero.
Their average gives $\mathbb E\max(w_i,w_j)$, bounded by $Y+2b_\infty+2\eta_Y$.
Thus (3) holds simultaneously for all $q\mid m$, including $1,m$, with its explicit $q/d$ cost.

The column replacements are monic of the original degrees.
In each permutation the rows reaching depth $t$ receive distinct column indices, so their weights sum to at least $\sum_{j=0}^{N(t)-1}\lfloor j/s\rfloor$.
For $N=ls+u$ twice that minimum is $sl(l-1)+2lu=N^2/s-N+u(1-u/s)$.
Integration handles fractional orders, zero depth and orders above the cutoff, and cancellation can only raise the valuation.
After squaring, $\int_0^C N(t)\,dt\le nC$ gives the asserted local bound.
Integrating $(N(t)/d)^2\ge 2N(t)/d-1$ gives $C-2D_p^*$ as a lower bound before multiplication by $q/s=k$, and the final loss in (4) is at most $qa_p/d$.

For $p\nmid m$ in the first set, the ratio orders divide $m/\ell_p$, and inversion forces the common nonzero residue to be a sign.
Compatible signs give equality of orders by the unit derivative, and incompatible signs give $D_p=a_p$.
For $p\mid m$ in the second set, unramifiedness gives integral orders in each conjugate field even when measured upstairs.
A positive order after raising to $p$ forces the same sign before raising by Frobenius.
For positive integral $v(z)$ and odd $p$ the term $pz$ has uniquely least order, including $p=3$ and $v(z)=1$.
Thus $C=\max(1,a_p-1)$ works also at $a_p=1,2$ and zero orders cost at most $a_p$.
Both cases give $D_p^*\le D_p$ and $C\ge a_p/2$.
For $C-2D_p\ge0$, using $k\ge2$ at full depth or $k\ge3$ at depth at least $a_p/2$ gives $k(C-2D_p^*)\ge 3a_p/2-6D_p$.
Otherwise $D_p>a_p/4$ and nonnegativity suffices.
Using the ordinary columns at every remaining numerator prime counts the base weight $Y$ once for this $q$.
Comparison with (3) costs at most $12b_f+4b_\infty\le12b$ in the bound for $Z_q$, giving (5).

Distinct assigned small factors divide $m$ jointly.
The stopping rule gives $q_iq_{i+1}>\sqrt d$ for consecutive groups, so three disjoint pairs would violate $m<d^{3/2}$.
Thus at most five applications of (5) suffice, including the empty-list case.
There are at most two larger factors, with at most two signs apiece.
For each such choice the nonzero integral norm counts the mean orders at every assigned prime and costs at most $mh/\ell+\log2$ after division by $d$.
These sets of numerator primes are disjoint, giving total large-factor weight at most $2b_f+8(mh/\sqrt d+\log2)$.
With (2) this gives (1), since $b/Y\to0$, $1/Y\to0$ and $\log(2d)/\sqrt d\to0$.
No lower growth rate for $Y$ relative to $\log d$ is needed.
Full congruence gives $n_p\mid m$ on every geometric root.
At squarefree reduction each inertia orbit has size one, and every prime of $K$ has an extension to the splitting field.
This proves the odd-prime consequence with error relative to $Y$.

### Pair residues at full exponent

Since $m/d\sim Y/\mu\to\infty$, (5) at $q=m$ gives no useful small error.
C901 v262 applies to the original strict records at the fixed ceiling one.
Power preservation gives singleton torsion classes.
The two coordinate alternatives in C901 v84 have either zero kernel or a kernel generated by disjoint whole block sums, with block size eventually greater than four.
A difference of two signed pair vectors has support at most four, so equality up to torsion forces identical pairs.
The products are nontorsion units, and Galois stability gives a squarefree integral polynomial with $D=d(d-2)/2$ roots and $d-2$ occurrences of each original index.

Now $m(1+\log(2D))/D=O(\log d/\sqrt d)=o(1)$.
Two independent ordered pairs are admissible with probability $(1-2/d)^2$ and yield independent uniform unordered pairs after conditioning.
Dropping the event from the numerator of the nonnegative conditional mean costs only its reciprocal probability.
Replacing the four magnitudes by one costs at most $4\mathbb E|T_i-1|=o(1)$ before multiplication by $mh$.
The sign mean is $(2\cdot4+8\cdot2)/16=3/2$, giving (7).

For each numerator prime, separability of $X^{m_p}-1$ gives exactly one lifted root reducing to $y^{s_p}$.
All other factors at $x_I^{s_p}$ are units, giving the required equality of orders also for $p\mid m$.
Applying the determinant separately within each residue class omits only nonnegative orders, and $m/s_p=m_p$.
Every product of positive order in the test reduces into $U_p$, so integrating the missing mass counts exactly the mean truncated deficit.
Each pair deficit is at most the sum of its two original deficits because $\epsilon^2=1$.
Averaging counts each index $d-2$ times, giving $d(d-2)D_p/D=2D_p$.
The cross term in the integrated square therefore costs at most $4D_p$ in addition to the constant $-a_p$.
Summing and applying (7) gives at most $(3/2+o(1))Y+(m/D)Y-Y+4b_f=(1/2+o(1))Y$.
This also includes the prime two.

Full precision gives total mass one throughout the depth interval, so Cauchy–Schwarz gives the lower bound $m_p/R_p-1$.
For a single prime power the entire weight is $Y$, hence $R_p\ge(2/3-o(1))m_p$.
For an odd prime of squarefree reduction, (1) then forces $n_p=m$ eventually, and the geometric ratio orders are prime to $p$, giving $m_p=m$.
In the reduced example $p\mid 2^m-1$ and $2\not\equiv1\pmod p$, so the residue of two has prime order $m$.
The exponents $\pm j$ are eventually distinct modulo $m$, and the ratio with exponent two still has order $m$.
The sum of two such exponents lies in $[-d,d]$, so the example has at most $2d+1=o(m)$ product residues.

### Lifted orders and interpolation

The power basis makes $s$ finite in the original order.
For odd $p$ the binomial expansion raises each positive exact depth by one under a $p$-th power and preserves depth under an exponent prime to $p$.
Thus the depth at $Tn$ is $s+v_p(n)$, and reduction forces $T$ to divide every return exponent.
This verifies the least order $L$ and integrality at level $e$.
The nonzero integral norm at level $s$ gives $Th\ge s\log p-\log 2$.
Writing $j=e-s\ge1$, the lower bound for $Lh/Y$ in v13 has a last factor bounded below by $1-\log 2/\log 3>0$.
Its first factor $p^j s/(s+j)$ increases with $j$ and dominates both $p/2$ and $3^j/(1+j)$.
On any subsequence where the bound stays bounded, $p,j$ remain bounded, so $Y=e\log p\to\infty$ forces $s\to\infty$.
The lower limit is therefore at least three, also when the prime varies.
The upper half of (2) gives $h(\beta_a)\ge Lh-Y-\eta_Y$ for every $a$ at the same record without any smallness assumption.
Taking the infimum first therefore gives $\liminf (\inf_a h(\beta_a))/Y\ge2$.

In the coordinate $X=\alpha(1+t)$ the first factor of $G$ equals $t$, and the second tends to $\alpha^L-1\ne0$.
The prescribed value gives residue $1/M$ in this coordinate.
Subadditivity of the positive log and $I(G)\le h+2\log2$ yield the cited integral comparison, with integrable logarithms at circle zeros.
For $F=\beta_a X^{-a}$, integrality removes all finite height contributions and the monomial has modulus one on the circle.
Hence $I(F)=h(\beta_a)$, and the cost $h+2\log2=o(Y)$ is uniform in $a$.
General interpolation, the initial precision and the existence of returns with full periods and dispersed products remain open here.

### Source scope

I found the cited evidence sufficient for the uses below.
I used the recorded editions and inspections of the classical results at their stated scopes without a fresh audit of their original proofs.
The height division comes from Smy08 and the local normalization agrees with BGH21.
The qualification in the Smy71 coefficient lemma leaves the strict reciprocity theorem applicable.
I checked each project result at the point of use and relied on the recorded reviews for earlier supporting arguments beyond that scope.

For Ope26u family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` I read the retained solution declaration on lines 11–25 and the cited definitions of the inequality, relative degree, field costs, tuple height and radical.
The solution file has SHA-256 `7bb000135df028c2be072fff2b5d59f9ffc3535a46eaa1b22d9c94cacf100a94`.
For $n=2,3$ and fixed $\varepsilon>0$, taking the ratio-field bound one and the identity extension allows unrestricted absolute degree and gives zero relative charge.
The nonzero homogeneous polynomial in the first $n$ entries precedes $u$ and the fields and equals one for triples.
The constant for fixed $u$ precedes the fields and tuple.
The tuple has nonzero entries summing to zero, its height uses one degree division, and each prime of unequal orders contributes its log norm divided by that degree once.
I accept this external statement at the recorded scope of the solution and reported comparisons.
No minimal exceptional set or effective threshold enters the argument.
I did not rebuild Lean, replay the checkers or audit the transitive proof closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Ordinary values and lifted orders](../../claims/Yin_C_G1036_v13.md#statement) | I checked all sequence hypotheses, quantifiers, normalizations and conclusions. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G1036_v13.md#origin) | I distinguished the counting comparison and the working observations from the proof inputs. |
| [Finding](#finding) | [Conjugates and finite losses](../../claims/Yin_C_G1036_v13.md#inputs) | I checked the record tail, common field, coefficient minima, finite averages and denominator. |
| [Finding](#finding) | [Inverse pairs](../../claims/Yin_C_G1036_v13.md#radii) | I checked (2), its one-sided use and the first absolute moment. |
| [Finding](#finding) | [Square norm](../../claims/Yin_C_G1036_v13.md#square) | I checked the normalization, positivity, signs and moments of the numerical lists. |
| [Finding](#finding) | [Exponent bound](../../claims/Yin_C_G1036_v13.md#scale) | I checked the common ideal lower bound, torsion exclusion and uniform contradiction at twice the exponent. |
| [Finding](#finding) | [Discriminants](../../claims/Yin_C_G1036_v13.md#upper) | I checked (3) at every divisor, including both endpoints. |
| [Finding](#finding) | [Local columns](../../claims/Yin_C_G1036_v13.md#columns) | I checked the triangular change, depth integral, floor sum and scaling in (4). |
| [Finding](#finding) | [Shorter powers](../../claims/Yin_C_G1036_v13.md#shorter) | I checked both prime cases, the common deficit, sign choices and (5). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G1036_v13.md#groups) | I checked the five-group bound, the four norm estimates and the squarefree consequence of (1). |
| [Finding](#finding) | [Pair products](../../claims/Yin_C_G1036_v13.md#pairs) | I checked distinctness, conditioning, the prime power part, integrated mass and (6)–(7). |
| [Finding](#finding) | [Support at full depth](../../claims/Yin_C_G1036_v13.md#support) | I checked the support constant, the single prime power specialization and the finite-field test. |
| [Finding](#finding) | [Exact orders](../../claims/Yin_C_G1036_v13.md#lift) | I checked both lower limits, uniformity in the shift, the residue and the integral comparison. |
| [Finding](#finding) | [Limits of the tests](../../claims/Yin_C_G1036_v13.md#limits) | I checked the full-congruence requirement, scope of the exclusions and remaining questions. |
| [Finding](#finding) | [C1028 v25](../../claims/Yin_C_G1028_v25.md#statement) | I checked the ordinary-value count as context for the single-scalar question. |
| [Finding](#finding) | [C1036 v12 concentration](../../claims/Yin_C_G1036_v12.md#radii) | I compared the single-binomial first moment as provenance only. |
| [Finding](#finding) | [C1036 v12 columns](../../claims/Yin_C_G1036_v12.md#determinant) | I compared the earlier common-depth change of columns. |
| [Finding](#finding) | [C1036 v12 logarithms](../../claims/Yin_C_G1036_v12.md#infinity) | I compared the earlier conditioning and four-sign calculation. |
| [Finding](#finding) | [C251 v1](../../claims/Yin_C_G0251_v1.md#scalar-period-jordan-formula) | I checked the prime-to-characteristic period on distinct geometric roots. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, the unit tail and the norm descent for every power. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked local degrees, extension, the product formula and inversion. |
| [Finding](#finding) | [C855 v2 unit norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I matched (SC17) with all original embeddings. |
| [Finding](#finding) | [C855 v2 bound](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the unit hypothesis and the use of (SC20). |
| [Finding](#finding) | [C855 v2 reciprocal case](../../claims/Yin_C_G0855_v2.md#explicit-radial-square-mass-consequences) | I checked (SC15) at the original degree. |
| [Finding](#finding) | [C933 v4 uniform estimate](../../claims/Yin_C_G0933_v4.md#statement) | I matched (1) at trivial twists, divisor one and fixed exponent parameter one half. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked extension of the common ideal, the degree sum and the field in (5). |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I verified the adopted proof of the common ideal estimate and its external scope. |
| [Finding](#finding) | [C933 v4 field cost](../../claims/Yin_C_G0933_v4.md#cost) | I checked (6)–(8) on the shrinking inputs at divisor one. |
| [Finding](#finding) | [C933 v4 monomials](../../claims/Yin_C_G0933_v4.md#binomials) | I checked the torsion alternatives and the degree bound under (9). |
| [Finding](#finding) | [C933 v4 curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the edge specialization and height comparison for each fixed factor. |
| [Finding](#finding) | [C933 v4 interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | I checked the dimension, nonvanishing and strict triple radical saving. |
| [Finding](#finding) | [C933 v4 quadruple](../../claims/Yin_C_G0933_v4.md#four-terms) | I checked the pullback, signed norm, unequal orders and order of limits. |
| [Finding](#finding) | [C933 v231 lists](../../claims/Yin_C_G0933_v231.md#weights) | I checked the ordered sum and unit weights. |
| [Finding](#finding) | [C933 v231 radial bound](../../claims/Yin_C_G0933_v231.md#radial) | I specialized (7) to the full root lists at depth one divided by the list size. |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I checked positivity, convergence and the off-diagonal and diagonal inequalities. |
| [Finding](#finding) | [C901 v262 hypotheses](../../claims/Yin_C_G0901_v262.md#statement) | I checked the ceiling and the uniform degree threshold for the original record. |
| [Finding](#finding) | [C901 v262 pair polynomial](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the signed coordinates, unit roots, degree and incidence count. |
| [Finding](#finding) | [C901 v262 inertia](../../claims/Yin_C_G0901_v262.md#depth) | I checked the individual ramification index bound by the residue multiplicity. |
| [Finding](#finding) | [C901 v84 block size](../../claims/Yin_C_G0901_v84.md#statement) | I checked eventual block size greater than four at ceiling one. |
| [Finding](#finding) | [C901 v84 coordinates](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two kernel descriptions used in C901 v262. |
| [Finding](#finding) | [C901 v163 record classes](../../claims/Yin_C_G0901_v163.md#rows) | I checked singleton classes against preservation of every power degree. |
| [Finding](#finding) | [C901 v5 local field](../../claims/Yin_C_G0901_v5.md#local) | I checked the inertia orbit in the field of each embedded root. |
| [Finding](#finding) | [C1036 v11 interpolation](../../claims/Yin_C_G1036_v11.md#statement) | I matched the ring, the exponent parameters and the integral for Laurent polynomials. |
| [Finding](#finding) | [C1036 v11 order](../../claims/Yin_C_G1036_v11.md#order) | I checked exact depth in the power basis and the least return modulo the stated prime power. |
| [Finding](#finding) | [C1036 v11 heights](../../claims/Yin_C_G1036_v11.md#heights) | I checked the pole coordinate and the upper bound for the numerator integral in (6). |
| [Finding](#finding) | [Den09 Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and the natural logarithm in Section 1 of v1. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR edition. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked primitive integer minima, rational height and division by degree in v2. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and exclusions on printed page 169. |
| [Finding](#finding) | [Smy71 proof inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope and endpoint qualification of the recorded inspection of pages 169–175. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer orders, residue degrees, absolute norms and the normalization on page 4 of v5. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum in Tag 09E8 for the finite separable extensions in use. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at the degrees of the original and monomial units in C933 v4. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I identified family 383, the relative statement and the solution at the cited revision. |
| [Finding](#finding) | [Ope26u equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | I checked the ratio degree, polynomial quantifiers, identity extension and varying absolute degree. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | I checked the single degree division, prime indicator and tuple height. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the scope of reported verification and the distinction between the challenge and solution. |
| [Finding](#finding) | [Ope26u solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I read the theorem declaration and proof entry on lines 11–25. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked the earlier coverage of uniform (1), the exceptional polynomial and the external evidence for C933 v4. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | I matched the fixed pair and inertia arguments of C901 v262 to the inspected finding. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the earlier coverage of the raw unit inequality and reciprocal specialization in C855 v2. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the strict-record descent in C933 v35 to its prior coverage. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I matched the field and product formula conventions of C1036 v7. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I checked prior coverage of the exact order and the integral comparison in C1036 v11. |
| [Finding](#finding) | [R2818](Yin_R_G2818_v1.md#finding) | I matched the common-depth kernel in C933 v231 to its prior coverage. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | I checked the earlier treatment of the positive kernel in C147 v272. |
| [Finding](#finding) | [R525](Yin_R_G0525_v1.md#current-lattice-profile-finding) | I checked the recorded self-review scope for the semisimple period in C251 v1. |
