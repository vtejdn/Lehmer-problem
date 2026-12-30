---
author: Yin
---

# Joint height under interpolation in one moving conjugate

## Finding

At 2026-12-30T12:51 UTC I found **no mathematical gap** in the full working text of C904 v317, including (1)–(17), both lower bounds, the sharpness example and the stated limits.
The SHA-256 of the entire file was `368EF0100F5786A029F4980F3BBD27434F51E6864E0697CAC90A41A415B67FBF`.
Sheng Yin is the human author of this record.
I reviewed the proof as a delegated Codex agent in a fresh isolated context with no role in its development or repair.
I received the fixed input, questions to test, Task scope and startup facts.
I formed my initial findings from the mathematical bodies with assessment histories and selectors withheld, then checked the relevant decisions, source evidence and earlier reviews at the interfaces below.
I used no development dialogue or author defenses.
This finding covers the intermediate Claim only and makes no Task assessment.

### Records, actions and joint height

The coefficient bound at measure at most $\log 2$ gives finiteness in each bounded degree.
A zero root could be removed, and any factorization into positive degrees would give a lower-degree factor of positive measure at most the record.
The two extreme coefficients have modulus one eventually, and Smy71 applies once $e^\mu$ is below its strict threshold.
If a power drops degree, the conjugates over each embedding of the power field have equal modulus.
Their product gives the relative norm with total measure $\mu$ divided by the degree of the power field over the norm field.
Its positive measure and lower degree contradict strict decrease.
Thus distinct conjugates have nontorsion quotient and compression leaves precisely the inverse pairs as labels.

At ceiling one the supported alternating factors act on blocks of size $d/(2u)$ with $u\ll\log^{36}(8d)$, hence $b\ge d^{2/3}$ eventually.
In the oriented case the representatives must come from the chosen half.
In the other case the fourth power of a lift of a three-cycle fixes the other roots and has even sign parity on the triple, so the available double flips give a pure cycle.
These cycles generate the required even permutations.
The auxiliary degree one in C995 concerns this action on the splitting field.
Successive choices of roots of transformed minimal polynomials and normality extend the action to the arbitrary finite Galois field $K$.
There are at least two spare labels for parity adjustment even after specifying all $q$ images.

The finite logarithm of a nonzero scalar is $-\operatorname{ord}_{\mathfrak p}(c)\log\mathrm N\mathfrak p$.
The principal ideal norm gives the product formula with every complex embedding counted, and the relative local degrees sum to the extension degree.
The monic integral denominator and integral Laurent numerator give pair maximum one at every finite prime.
Factoring the denominator out of the circle maximum leaves $\log^+|f^\sigma|$ almost everywhere.
Each $x_j$ contributes $h=\mu/d$ in the embedding mean, and every torsion factor contributes zero, including any canceled factor.
This proves (1) for the given presentation and the reduced height.

### The diagonal and the matching

Interpolation is coefficientwise on distinct nodes and the diagonal takes the nonzero value $\tau_{\mathbf t}(N(x_i))$ at every available node.
At every finite prime the factors $Y-s$ and the given values $N_{\mathbf t}$ have coefficient norm at most one.
Each Lagrange denominator uses a subset of the unordered pairs, all of whose logarithmic costs are nonnegative.
Substitution $Y=X$ only adds coefficients within each resulting power, so the ultrametric bound survives every collision of exponents.
A uniform subset of size $r+1$ includes a pair with probability $r(r+1)/(n(n-1))$, also valid at $r=0$.
Summing at all primes and dividing by $[K:\mathbb Q]$ gives this factor times the mean log modulus of the Vandermonde.
The row norm bound costs at most $(n/2)\log n+(n-1)\mu$ since the embedded nodes are distinct roots of the same $P$.
For the leading Laurent coefficient the product formula bounds its mean log modulus below by the negative of that finite cost.
Jensen after a monomial shift gives (4), and the other $q-1$ factors in (6) cost exactly $(q-1)h$.
The combined loss is $O(q^4\log(2b)/b+qh)=o(1)$ for every selected row.

For each fixed full tuple, right multiplication by $\tau_{\mathbf t}$ preserves uniform measure on the embeddings.
This gives the same mean $I(f)$ for the common variable $\mathcal Y$ independently of the choices of lifts.
Over the fixed field of the subgroup of lifts of the supported even permutations on $B$, the $k$th powers have orbit size $b$ for every $k\ge1$ and height $kh$.
Every embedding of the fixed field has equally many extensions.
C981 v2 thus bounds the embedding average of the squared phase means by $6kh+3\log(2b)/b$ and also by one.
Summing with weights $k^{-2}$ on either side of $1/h$ costs $O(\log(2b)/b)$ since $h\le1/d\le1/b$.
At each cut coordinate the initial rank intervals are nested, even for equal arguments.
Parseval for the translated interval and Cauchy–Schwarz give the square root of this cost for the mean distance in turns.
Chordal distance adds a factor at most $2\pi$, and the radial cost is $O(\mu/b)$ by the unit product and $\bigl|\log |s|\bigr|\le1$.
Consequently the good embedding and cut pairs have probability at least $1-O(q^{-13})$ by Markov's inequality at $q^{-18}$.
In particular all but an $O(q^{-13})$ fraction of embeddings have good cuts of probability at least one half, by applying the same inequality to the conditional failure probability.

### Poisson averaging and the exceptional set

Fix the embedding, cut, circle point, other labels and their samples.
The remaining label is uniform over the $n$ choices because the matching depends only on the embedded set and the cut.
Its sample has density $b/n$ on the available arcs.
The inverse disk map has boundary Jacobian $K_a$.
The transformed linear factor has numerator $(sz-\rho)+(z-s\rho)w$ and denominator $1+sw$.
Their log means give (9), including boundary zeros.
When $\rho=sz$ the numerator is a nonzero constant times $w$, so the same formula holds directly even though the centered Jensen statement assumes a nonzero center value.
The squared modulus of $(1-v)/(1-sv)$ on the circle is maximal at $v=-1$.
Hence each numerator zero costs at most $-\log(1-a/2)\le a$ relative to evaluation at $z$, while the denominator contributes $\log(1/a)$.
The argument allows a specialization of smaller degree, including a nonzero constant.
All exceptional circle points from vanishing denominators and diagonals form a finite set at fixed data.

On $\mathcal G$, the missing arcs, matching errors and zero neighborhoods cost at most $(q-1)/b+q^{12}W+(r+1)q^{-7}=O(q^{-5})$ in arclength.
Thus $1-Z=O_\lambda(q^{-4})$ and the relative density on retained points is $(n/b)K_a/Z$.
The change of distance is at most $q^{-12}$ against distance at least $q^{-7}$, giving total logarithmic error $O((r+1)q^{-5})$.
Normalization preserves the possibly unbounded constant term in the logarithm exactly.
Each normalized zero term is at most $\log 2$ with full mean at least $\log a$, so the total loss there is $O_\lambda(rq^{-4}\log q)$.
For the denominator, integrating $\min(\delta,e^{-v})$ gives loss $O_\lambda(q\delta\log(2/\delta))$, interpreted as zero at $\delta=0$.
These errors vanish uniformly through $r=q^2$ and positivity allows the discarded part of the weighted $\mathcal Y$ to be restored in (11).

The nonzero integral Vandermonde on $B$ has mean negative logarithmic part at most its mean positive part.
Using (5) and the distance bound $2e$ therefore gives (12) even when the bad cuts depend on the embedding.
Among the $m=\lfloor n/\log q\rfloor$ smallest values there are enough nodes for interpolation.
Each uses the very same denominator in $g_i$ and satisfies $|g_i(t)|\le(1+e)\exp(\mathcal Y_{(m)})$.
At least $(n-m+1)/n\ge1-1/\log q$ of the values reach this order statistic.
Averaging the interpolation denominators multiplies the full sum of negative pair logarithms by at most $r(r+1)/(m(m-1))$.
Since $m\asymp b/\log q$, (13) has integrated error on the bad event at most
\[
 O\left(q^4\log^2 q\left(q^{-13}+\frac{\log(2b)}b\right)\right)=o(1)
\]
for each row.
This recovers the signed diagonal mean on the omitted embeddings without a bound on the size of the numerator.

### Selection, the two estimates and sharpness

The first acceptable scale using all positions bounds each index $l_i$ from above.
The positions at that scale contribute at most $1+2\eta$.
At an earlier scale the existence of even one such position forces the common threshold into an interval of length $2/(qa_l)$ and bounds the entire contribution there by $1+2\eta+2/\lambda$.
Summing the interval probabilities gives at most $4/(\eta\lambda)$.
This proves (14) pointwise after averaging the common threshold and permits any subset by positivity.

Fix the row $(i,\mathbf t_{\hat i})$ before sampling embeddings.
Among the embeddings with $\sigma B=V$, precomposition by a lift of any supported even permutation is a bijection.
It makes the image distributions identical for every ordered input of length $q-1$.
Averaging these identical laws over the inputs gives the uniform law because each embedding bijects the two sets of tuples.
Thus every specified ordered image has conditional frequency $(b-q+1)!/b!$.
The cut and $z$ are independent, and the matching and $\mathcal G$ are determined by $V$ and the cut.
This leaves the other samples distributed as independent uniform points conditioned to hit distinct arcs for every fixed row, regardless of its interpolation degree.
No such independence of $g_i$ is needed.

For independent samples the centered kernel has variance at most $2/a$ and fourth moment at most $8/a^3$ by its supremum and mean.
A contributing index pattern has one index four times or two distinct indices twice each, with three possible pairings.
Division by $q^4$ gives the bound $8/(qa)^3+12/(qa)^2$, and the probability of distinct arcs is at least $1-\binom{q-1}{2}/b\ge1/2$, so conditioning costs at most a factor of two.
The event $l_i>l$ forces deviation greater than $\eta$.
Markov's inequality contributes $\eta^{-4}$, and weighting these tail bounds by $q(a_{l+1}-a_l)\le qa_l$ gives the geometric sums in (15).
Concavity of the logarithm then gives the lower bound on the mean gain in (16) with the same conditioning.
Selection uses the original row alone, so both gains and losses retain the factor $p_R$ even for a vanishingly rare selection.

The radius and both event indicators are fixed in the remaining label average.
For a fixed full tuple and samples, $\mathcal Y$ is common to all positions and independent of the threshold.
Thus (14) bounds the good contribution, and the exceptional contribution costs the multiplier $(1-1/\log q)^{-1}$ on the disjoint complement.
The larger multiplier suffices for their sum.
The signed terms recombine into (6) on each selected row, and the positive part of the parenthesis in (17) is at most $\log q+O_{\lambda,\eta}(1)$.
This justifies removal of the good probability with error $p_R o_{\lambda,\eta}(1)$ and no division by $p_R$.

For $R=\max r_i=o(q\log q)$, division by $\log q$ leaves lower limit at least $1/M_{\lambda,\eta}$.
Taking $\lambda$ large before taking $\eta$ small gives (2).
For $R=Aq\log q$ choose $A\lambda<1/4$ and then $\eta$ large enough for $AB_{\lambda,\eta}<1/2$.
For instance $c_A=1/(4M_{\lambda,\eta})$ works eventually in (3), including $p_R=0$.
At $q=\lfloor b^{1/64}\rfloor$, the bounds on $b$ give $\log q\asymp\log d$, so height $o(\log\log d)$ forces $p_{Aq\log q}=o(\log\log d/\log d)$ for every fixed $A>0$ by (1) and (3).

For $N=XD'$ the value at $x_j$ is $x_j\prod_{k\ne j}(x_j-x_k)\ne0$ and each transported numerator is affine in each label.
The leading coefficient $q$ gives the lower height bound.
On the comparison torus the real part of $XD'/D$ is $q/2\ge1$ almost everywhere and exceeds $q/2$ outside the circle.
The numerator therefore dominates on the circle and has no exterior zeros.
The scaled pair is polynomial in the reciprocal coordinates for exterior roots, so successive submean bounds for the truncated log maximum apply.
Compactness gives the common boundary limit $\log q$ even with coincidences, and removing the scaling costs $qh$ on average.
Thus $\log q-qh\le I(f)\le\log q$ with $qh=o(1)$, proving sharpness along the hypothesized records.

At one pole the common factor in C904 v310 costs $(d-1)h$ and the remaining pair costs at most $\log 2+h$.
At bounded height the constant orders of C904 v313 outside a bounded set would be positive throughout the unmarked part of the selected half once $q$ exceeds the exception count.
This contradicts $q=o(b)$.
The square root bound there needs the composition hypothesis, and the logarithmic derivative has much smaller cost.
The binary degree of C904 v312 concerns the correction under cycle choices.
Here the degree refers to the whole numerator.
For S48 the divisibility gives integral coefficients and evaluation at $x_j$ leaves just the nonzero signed term with factor $(x_j^M-1)/a$ times $D'(x_j)$.
The residue is $\epsilon_{x_j}/a$.
Multiplying both entries by $P/D$ adds $(d-q)h$ by the same local calculation as (1).
The estimates precede the earlier-degree selection and supply no construction for unrestricted degrees or complete blocks.

### Source scope

I checked the cited local source inspections against the normalizations and hypotheses used here.
Smy08 supplies the degree divisor in absolute height, Den09 the probability integral and BGH21 the integer prime orders.
I used the strict theorem of Smy71, the centered formula in Hay59 and the finite characteristic-zero conventions in Mil22 at the recorded scopes.
The display qualification in Hay59 is covered by its centered formula and the direct linear calculation above.
The block estimate uses AV12 only through the reviewed two-coordinate application in C901 v150.
I reused the established primitive group inputs at the stated block interface.
I found no unresolved source issue affecting this argument.
This review includes no fresh audit of the original publications or of the full classification arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v317.md#origin) | I checked the scope of the moving pole construction. |
| [Finding](#finding) | [C904 v317 statement](../../claims/Yin_C_G0904_v317.md#statement) | I checked the full hypotheses, choices of lifts, height convention, both uniform bounds and their consequence for small height. |
| [Finding](#finding) | [Diagonal](../../claims/Yin_C_G0904_v317.md#diagonal) | I checked nonvanishing, all finite primes, subset probabilities, determinant estimates and the signed mean in (4)–(6). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0904_v317.md#arcs) | I checked the embedding average, rank matching, (7)–(8) and the remaining label law. |
| [Finding](#finding) | [Poisson averages](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9)–(11) including center and boundary zeros, the retained density and uniform errors. |
| [Finding](#finding) | [Exceptional embeddings](../../claims/Yin_C_G0904_v317.md#exceptional) | I checked (12)–(13) with the fixed denominator, the order statistic and the integrated loss on each row. |
| [Finding](#finding) | [Simultaneous radii](../../claims/Yin_C_G0904_v317.md#scales) | I checked the first acceptable scales and the pointwise bound (14) with a shared threshold. |
| [Finding](#finding) | [Selected rows](../../claims/Yin_C_G0904_v317.md#selection) | I checked the exact conditional tuple frequencies, fourth moments and (15)–(16) after selection. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0904_v317.md#bounds) | I checked (17), the factor on all errors, the two parameter choices and the limit order. |
| [Finding](#finding) | [Sharpness and limits](../../claims/Yin_C_G0904_v317.md#limits) | I checked the derivative and single pole examples, comparison scopes and the two S48 presentations. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima through the current degree, reciprocity and the degree of every power. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I checked the ceiling, degree and auxiliary field parameters. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the block size and pure even permutations on the chosen representatives. |
| [Finding](#finding) | [C904 v313 statement](../../claims/Yin_C_G0904_v313.md#statement) | I checked the pair convention, the bounded exception count and the special hypothesis of (6). |
| [Finding](#finding) | [C904 v313 heights](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, local maxima, field invariance and cancellation in (7). |
| [Finding](#finding) | [C904 v313 orders](../../claims/Yin_C_G0904_v313.md#orders) | I checked the constancy of signed orders outside the union of the two exceptional sets. |
| [Finding](#finding) | [C904 v313 comparison](../../claims/Yin_C_G0904_v313.md#limits) | I checked the logarithmic derivative example and the limits of the composition estimate. |
| [Finding](#finding) | [C904 v312 lifts](../../claims/Yin_C_G0904_v312.md#statement) | I checked normal extension of the actions and the different degree assumption in (7). |
| [Finding](#finding) | [C904 v312 arc bound](../../claims/Yin_C_G0904_v312.md#signs) | I checked the probability estimate for a disk of arbitrary center. |
| [Finding](#finding) | [C981 v2 hypotheses](../../claims/Yin_C_G0981_v2.md#statement) | I checked the specialization to one block and the unit and action assumptions. |
| [Finding](#finding) | [C981 v2 phases](../../claims/Yin_C_G0981_v2.md#phases) | I checked power orbits and the summation giving (4). |
| [Finding](#finding) | [C981 v2 ordering](../../claims/Yin_C_G0981_v2.md#matching) | I checked the nested ranks and Parseval estimate with uniform arclength as the second measure. |
| [Finding](#finding) | [C983 v1](../../claims/Yin_C_G0983_v1.md#derivative) | I checked (5)–(6) at exponent one with unit weights and the scaled boundary proof. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#statement) | I checked the earlier-degree condition and its pole count scope. |
| [Finding](#finding) | [C904 v310 example](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the bounded pair at one pole and the stated residual construction. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure and absolute height in the inspection of pages 322–327. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) and the circle zero convention in the TIFR edition. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite normality, separability, conjugates and the embedding counts in the 2022 book conventions. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked its independent coverage of C904 v313 at the pair, order and composition interfaces. |
| [Finding](#finding) | [S48 application](../../strategies/Yin_S_G0048.md#selected-poles) | I checked the integral correction, prescribed signs, divisibility and residues as application data. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision solely to identify the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted domain solely for scope. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the repeated embeddings in the relative norm identity (17)–(19). |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) | I checked the independent factors in the action on inverse pairs at the established primitive group inputs. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the two cases for signs and the choice of a half in the oriented case. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#action) | I checked support after taking the fourth power and removing the remaining even flips. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted block bound (2) with two roots per label. |
| [Finding](#finding) | [C901 v150 curve](../../claims/Yin_C_G0901_v150.md#curve) | I checked the two-coordinate estimate and its specialization to labels in one block. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) | I checked the relative phase estimate (3) and its use over the fixed field. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) with ramification and residue degrees included. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the sign and field degree in the scalar product formula. |
| [Finding](#finding) | [C904 v28](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the reciprocal variable method used in the derivative example. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for monic irreducible minimizers. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime orders and ideal norm weights on page 4. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable probability integral and Laurent shifts in Section 1. |
| [Finding](#finding) | [AV12](../literature/AV12/Yin_U001.md#av12-u001) | I checked the published Theorem 1.1 at dimension one in the two-dimensional torus. |
| [Finding](#finding) | [AV12 degree](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the degree parameter from Definition 2.1(iii) for a plane curve. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the record reduction in C933 v35. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked coverage of the supported actions and size estimate used from C995 v1. |
| [Finding](#finding) | [R2697](Yin_R_G2697_v1.md#finding) | I checked coverage of the relative phase and matching estimates in C981 v2. |
| [Finding](#finding) | [R2699](Yin_R_G2699_v1.md#finding) | I checked coverage of the positive weight bound in C983 v1. |
| [Finding](#finding) | [R2870](Yin_R_G2870_v1.md#finding) | I checked coverage of the arc estimate and binary degree comparison in C904 v312. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of the selected record and single pole comparison in C904 v310. |
