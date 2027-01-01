---
author: Yin
---

# Rational factors in signed binomial values on shrinking records

## Finding

At 2027-01-01T20:11 UTC I found the full argument of [C1036 v12](../../claims/Yin_C_G1036_v12.md#statement) mathematically supported under its stated hypotheses and the accepted external inputs below.
For each fixed list length the eventual quotient bounds are four entries with pairwise coprime oriented numerator moduli and twelve distinct oriented numerator pairs with arbitrary overlap.
For single binomials all signed exponents eventually agree, (4) holds for each coincident pair, and two coprime numerator moduli cannot persist on a subsequence.
The argument leaves existence of a single such factor open and gives no verdict on the unrestricted Lehmer problem.

I conducted this initial independent review for Sheng Yin in a fresh isolated agent context and took no part in developing the proof.
I checked the entire working file with SHA-256 `49628B679E085D0A06E10AFC4B7239A3CA5605B0D8151DCEA00C1FC7CA9BE75A`.
I formed my first findings from the candidate and the relevant mathematical bodies of its fixed inputs before consulting their decisions, source evidence or prior findings.
I received no proposer discussion or author defense.
I matched C933 v35 and v4, C1036 v7, C855 v2, C901 v262, C992 v28 and the eight directly cited edition and source records to local revision `ea6e864506bd02c998ea783d76eb270a063336f6`, with line endings normalized.
I checked C1036 v11 and C1028 v24 at the separately cited working versions.
This finding covers the candidate and the applicability of the selected inputs at the uses below.

### Records and the product polynomial

Haar probability, the centered Jensen formula after removal of zero roots and the integrable circle zeros give the root sum with multiplicities and the term $\log|c|$ for the leading coefficient.
At the ceiling $\log 2$ the coefficient bound $2\binom ji$ at degree $j$ gives finiteness in bounded degree, so $d$ tends to infinity.
Strict improvement excludes a zero root and a factorization with a positive lower-degree factor.
Below $\log 2$ the constant term has absolute value one, and positive measure excludes torsion.
Smyth's strict threshold applies eventually and gives inverse pairs without fixed points.
If $L=\mathbb Q(\alpha^n)$ had degree less than $d$, all extensions of a given embedding of $L$ would give the same modulus of $\alpha$.
The relative norm $\gamma$ from $\mathbb Q(\alpha)$ would therefore have total measure $\mu/[L:\mathbb Q(\gamma)]$ in its minimal polynomial, contradicting strict improvement.
In particular two distinct conjugates cannot have torsion quotient.

The block result used in C901 v262 thus acts on the original $d/2$ inverse pairs.
For ceiling one its block size $d/(2u)$ tends to infinity since $u\ll(\log(3d))^{212}$.
In the independent case the relation space is zero, and in the oriented case every nonzero relation contains an entire block in its support.
A product from different pairs has two nonzero signed coordinates, and a difference between two such vectors has support at most four.
Consequently no product is torsion and equality modulo torsion forces the same two labels with the same signs, even when the pairs being compared share an index.
Galois stability and integrality give a monic squarefree integer polynomial of degree $D=\binom d2-d/2=d(d-2)/2$.
Each root of $P$ occurs $d-2$ times, and each root of $W$ has exactly two ordered presentations.
The squared Vandermonde determinant is a nonzero integer even if $W$ factors.

Writing $v=\operatorname{ord}_v/e_v$ on elements gives $\omega_v v(z)\log p=\operatorname{ord}_v(z)\log\mathrm N v/[K:\mathbb Q]$.
The local degree sum and all complex embeddings give (5) with the displayed sign and preserve the normalized minimum of two orders on extension.
The identity puts $\beta_i$ in $\mathbb Q(\alpha)$, so averaging over the original conjugates counts its embeddings with equal multiplicity.
For a rational $c$ with $cz$ a unit, the finite parts of $h(z)$ and $h(1/z)$ cover respectively the log numerator and log denominator of $c$.
Applying this to the ratio of coincident single binomials proves (4) for arbitrary shifts.
The positive and negative parts of the logarithmic radii each have sum $\mu$.
C855 v2 gives $1/10\le d\sum_j\ell_j^2\le2d\mu^2$, hence (6) for the absolute height $h=\mu/d$.

### Gaps, radii and the power range

All displayed binomials are nonzero at $\alpha$ by nontorsion, and the two Laurent rows together have at most four terms with coefficients in $\{1,-1\}$, giving projective coefficient height zero.
Reciprocation in (1) swaps the binomials, negates the shift, preserves both heights and makes $0\le\log|c|\le Y$.
The mean absolute error in (7) is bounded by the two archimedean parts of the heights of $\beta$ and its inverse.
Inversion of the root preserves $L_{k,\tau}$ because $|\tau|=1$ and $\tau^2=1$.
The two triangle inequalities give (8), using the positive part for $u<\log 2$.
Subtracting the inverse logarithms and using $\mathbb E|\ell|=2h$ gives the first inequality in (9), while averaging gives the second.

A proper vanishing sublist of the four labelled terms would require a two-term cancellation.
Within a binomial this forces torsion, and across binomials it gives a unit $c\beta$ with $Y\le b$.
At a positive gap the common nonzero partial sum thus admits the two archimedean estimates even for negative shifts.
Together with the finite coefficient maxima these give $0\le Y+b+\log 4-(v_0-u_0)h$.
Translating the second pair to the first center changes each sorted entry by at most $|m-n-2a|/2$.
The centered middle gap is $\min(m,n)$, so (9) adds at most $2b$ to the gap cost, including for tied exponents.
For $m\ge n$ the lower bound on $L_{m,\epsilon}$ is needed only for $m|\ell|/2\ge\log 2$.
This gives the stated excess estimate for $(m-n)_+hT$ over $Y$, which is automatic for $m<n$.
By (10) the excess for $r_iT$ over one has mean at most $(5b_i+2\log 2+\log 4)/Y_i$.
Since $\mathbb ET=1$, this proves (11).

For (3) integrality forces $\log B\le h(1/\beta)=b$, so the displayed orientation eventually has $\log|A|=Y$.
Taking the positive part after averaging the inverse logarithms contracts the distance to $Y$.
The resulting error $3b+\log 2$ gives both $mh/Y\to1$ and $\mathbb E|T-1|\to0$.
These estimates require no separation between rational heights.

At every numerator prime the denominator binomial is integral and the shift is a unit.
Thus each conjugate loses at most its own negative multiplier order in (13), with total weighted loss at most $b_i$.
The product formula and $|z^m-\epsilon|\le2\max(1,|z|)^m$ give (14).
Taking a conjugate in another inverse pair excludes the torsion-product exception, and $1-z^{2m_i}$ contains the required signed factor for either sign.
Taking the minimum loses at most the sum of the two deficits, giving (15).
For fixed $\kappa>0$ on any violating subsequence $N=2m_i\ge d^{1+\kappa}$, C933 v4 applies with $q=1$, $k=N$, both twists one, every power of degree $d$ and $0<dh\le1$.
Its uniform $o_\kappa(Nh)$ contradicts $G\ge Y_i-2b_i$ because $Nh=O(Y_i)$ by (11) or (12).
Taking $\kappa=1/2$ gives $\max_i m_i=o(D)$ for fixed $t$.
This controls the oriented numerator alone.

### The external estimate

I checked the common-ideal argument in C933 v4 through its four-term estimate.
I accept relative Theorem B of Ope26u, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the statement and normalization documented in the cited source unit and R1818.
The identity extension has ratio-field degree one and zero relative ramification charge.
The absolute field degree can vary, and the homogeneous exceptional polynomial precedes the degree exponent and field.
Only the triple has forced polynomial one.
I checked these points against the recorded primary declaration and comparison evidence, including the distinction between the challenge placeholder and the solution proof term.
The present source unit agrees on these uses with the formulas and evidence recorded in R1818.
I relied on the recorded source inspections without reopening original source files, rerunning Lean or the external comparisons, or independently auditing the transitive source proofs.
I found no missing source justification for the uses in v12 at this level of acceptance.

In the untwisted application put $\rho=\kappa/(1+\kappa)$ and $H=Nh$.
Voutier's Corollary 2 gives $H\gg N^\rho/\log^3(3N)$.
For fixed $F$ the field $E=F(\alpha,\alpha')$ has degree $D_E\ll_F d^2$ and normalized log discriminant $O_F(1+\log D_E)$ by the integral products and the embedding row bounds in C933 v4.
The cost with exponent $\rho/8$ is $o(H)$ in these fields.
Only the normalized ideal minimum needs transfer to the splitting field.

For a fixed nonconstant monomial a putative constant value puts the second conjugate in $\mathbb Q(\alpha,c)$ when its exponent is nonzero, by power stability.
The underlying nontorsion monomial then has degree $O_c(d)$, so the same height bound contradicts its fixed powered value.
For an irreducible Laurent factor with two-dimensional Newton polygon the edge root removes at least one degree in the invertible fiber variable.
The filtration therefore gives dimension at most $l(s-1)$, strictly below $s(b+1)$ for the chosen rectangle.
The smaller degree in that variable gives coprimality over $F(U)$, and clearing denominators excludes vanishing of the interpolant by the fixed monomial test.
The resulting radical coefficient $(b+(s-1)m)/(b+a)<1$ contradicts the triple bound because the first coordinate height dominates $H$ up to fixed constants.
The projective recovery $X=-a_1/a_2$, $Y=-a_3/a_4$ on the indicated open set makes the four-term exceptional pullback nonzero, so this fixed-curve argument applies for each fixed $\varepsilon$.
Orders $t,t,s,s$ subtract one minimum from the height and at least twice the minimum from the sum bounding the radical.
Keeping the signed norm at infinity gives $\limsup G/H\le2\varepsilon/(1+2\varepsilon)$ before $\varepsilon$ decreases to zero.
No effectiveness or minimal exceptional set enters this use.

### Finite and infinite estimates for the same discriminant

Fixed $t$ permits common $\eta,Z$ in (17) by taking the maximum relative height error and the minimum rational height.
For each identity the discarded mass is at most $b_i/\eta^2+Z^2\log Z$.
The union bound removes at most $t\eta d$ roots at one place, hence at most $2t\eta D$ unordered products.
All retained depths exceed $v(2)$ and $1/(p-1)$ uniformly, including above two because there $a_{ip}>Z$.
Opposite signs at equal exponent cannot survive at the same place.
Multiplication squares the common sign, and Bézout's identity on units gives the lower bound for $w_v$ even with negative coefficients.
At a minimizing product the binomial expansion for a $p$th power has first term of strictly least order since $(p-1)w_v>1$.
A prime-to-$p$ power preserves depth, so iteration gives (19) also at ramified places.
The ratio in (20) is at most $1/(p w_v)$, uniformly small in both ranges of $p$.

The monic column change preserves the Vandermonde, and the omitted differences in the full square have nonnegative orders.
After division by $D^2w_v/g_v$ the floor bound in (21) is at least $(D_v/D)^2-D_v(1+2g_v)/D^2=1-o(1)$ uniformly by (16).
At each place (19) bounds the weighted sum in terms of a single depth, with error in the reciprocal weights at most $t$ times the maximum in (20).
Multiplying by the place weights and using (17) gives (23) even for weights varying by record, since every loss is relative to the corresponding $Y_i$.
Coprimality makes each retained set a singleton when nonempty.
For distinct signed pairs the sign exclusion makes the local positive integers $u_{iv}$ distinct, yielding the harmonic bound.

The sum of product logarithms is zero by the incidence count.
Ordering them maximizes the determinant term with exponents in the same order, and summing pairwise maxima gives the factor $1/(2D^2)$ in (24).
The factorial term divided by $h$ is $O(\log d/\sqrt d)$.
Conditioning two independent ordered draws of pairs costs at most $(1-2/d)^{-2}$ for the absolute difference, with uniform product law by the two presentations.
Symmetry permits independent signs also at radius zero, and the factor $2h$ cancels the half in (24).
The expectation in (25) is bounded by four throughout.

Along a subsequence with $r_*=\max_i r_i\to r$, the mean excess for $r_*T$ is bounded by the sum of the individual mean excesses.
Replacing $r_*$ by $r$ costs at most $|r_*-r|$ since $\mathbb ET=1$.
For fixed $r>0$ truncation costs $o(1)/r$ per variable, and convex interpolation gives independent endpoint variables with nonzero probability $r+o(1)$.
The conditional sign means $0,1,1,3/2,3/2$ give $F(r)=4-6r+6r^2-5r^3/2$.
At zero the triangle bound suffices.
The bound $r^2(7-5r)\le2+20/27$ proves $(1+r)F(r)\le4$.
For (3) replacement by one costs at most $4\mathbb E|T-1|$, giving $3/2$ in (27).

### Counts and coincidences

The lower bound with unit weights gives $t/C\le(1+r)F(r)$ since $m_i h/Y_i\le1+r+o(1)$.
Selecting five coprime entries or thirteen distinct signed pairs preserves (2) by fixed list length, even when the selections change.
The first choice gives $5>4$ and the second gives $13/H_{13}>4$ since $H_{13}=1145993/360360$.

Two single values with unit weights and $C=1$ would give $S/h\ge2-o(1)$.
This excludes coprime moduli even for identical signed pairs and excludes opposite signs at the same exponent by the common-root test.
For unequal exponents with no divisibility, both reduced exponents at a shared place are at least two, so their reciprocal sum is at most one.
For $m_2=km_1$ the weights $1-1/k,1$ work at shared and singleton places and give at least $5/3-o(1)$ for every $k\ge3$.
At $k=2$ these weights reach only $3/2$.
For a negative second sign, multiplying $z^{m_1}-\epsilon_1$ by the integral $z^{m_1}+\epsilon_1$ forces $z^{2m_1}-1$ to have order greater than $v(2)$ at any common retained root.
The same bound for $z^{2m_1}+1$ contradicts their difference, so unit weights apply.
A positive second sign allows division by the first nonzero factor, producing exponent $m_1$ with sign $-\epsilon_1$ and shift $a_2-a_1$.
Here $Y_2/Y_1\to2$ by (12), so the reduced rational quotient has height at least $Y_2-Y_1\sim Y_1$, while its multiplier has height at most $b_1+b_2=o(Y_1)$.
The equal-exponent opposite-sign exclusion applies regardless of cancellation in that rational quotient.
Finitely many index pairs suffice for eventual agreement of the whole list.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparison](../../claims/Yin_C_G1036_v12.md#origin) | I distinguished the exact-order motivation and the use of C1028 v24 from the new list estimates. |
| [Finding](#finding) | [C1036 v12](../../claims/Yin_C_G1036_v12.md#statement) | I checked both fixed-length assertions, orientation, varying parameters, (2), (4) and the ordinary values. |
| [Finding](#finding) | [Conjugates and weights](../../claims/Yin_C_G1036_v12.md#inputs) | I checked the record tail, (5)–(6), the rational height comparison and the multiplicities in the product polynomial. |
| [Finding](#finding) | [Radii and gaps](../../claims/Yin_C_G1036_v12.md#radii) | I checked (7)–(12), including tied exponents, the translated gap and the single-binomial denominator. |
| [Finding](#finding) | [Numerator powers](../../claims/Yin_C_G1036_v12.md#powers) | I checked (13)–(16), the distinct conjugate, both signs, the uniform range and the external input. |
| [Finding](#finding) | [Common conjugates](../../claims/Yin_C_G1036_v12.md#places) | I checked the discarded weight, simultaneous depth, common signs, greatest common divisor and uniform lifting error in (17)–(20). |
| [Finding](#finding) | [Finite determinant](../../claims/Yin_C_G1036_v12.md#determinant) | I checked (21)–(23) with a single local contribution and weights allowed to change between records. |
| [Finding](#finding) | [Infinite estimate](../../claims/Yin_C_G1036_v12.md#infinity) | I checked (24)–(27), the conditional sampling law, the limit at zero, convexity and the sign averages. |
| [Finding](#finding) | [Quotient counts](../../claims/Yin_C_G1036_v12.md#counts) | I checked both subsequence selections and the exact harmonic threshold. |
| [Finding](#finding) | [Single values](../../claims/Yin_C_G1036_v12.md#one) | I checked the coprime case, both equal-exponent possibilities, nondivisibility and all multiples including both doubled signs. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1036_v12.md#limits) | I checked the distinction between bounds on lists, the existence of a single factor and a uniform measure bound. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in Section 1 of arXiv v1. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of circle zeros in the TIFR edition. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the conversion to absolute height, the rational denominator and complex multiplicities in the v2 convention. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), bounded-degree attainment, the unit and reciprocal tail and the norm descent for every power. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the algebraic-integer exclusions and the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published proof inspection and the coefficient lemma qualification. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integer ideal order to rational prime normalization in Section 2 of v5. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the local degree weights, field extension and product formula used in (5). |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I checked the raw square norm for the full list of embeddings of a unit. |
| [Finding](#finding) | [Raw square norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the application of (SC17) and (SC20) to a nontorsion unit of degree $d$. |
| [Finding](#finding) | [Reciprocal floor](../../claims/Yin_C_G0855_v2.md#explicit-radial-square-mass-consequences) | I checked the reciprocal optimization in (SC14)–(SC15) on the power-stable input. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the reciprocal case in the conclusion (SC20). |
| [Finding](#finding) | [C901 v262](../../claims/Yin_C_G0901_v262.md#statement) | I matched the strict degree record and fixed measure ceiling one. |
| [Finding](#finding) | [Product construction](../../claims/Yin_C_G0901_v262.md#pairs) | I checked support on at most four labels, uniqueness modulo torsion, integrality, degree and incidence. |
| [Finding](#finding) | [Product decision](../../claims/Yin_C_G0901_v262.md#decision-pair-products-on-original-strict-records) | I checked the adopted proof of the product construction on the original degree. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | I checked that the strict record has singleton conjugate classes modulo torsion. |
| [Finding](#finding) | [C901 v84](../../claims/Yin_C_G0901_v84.md#statement) | I checked the block size bound for a fixed ceiling. |
| [Finding](#finding) | [Block coordinates](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two kernels of the signed coordinate map used for product uniqueness. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the compression hypothesis and the number of blocks on the original labels. |
| [Finding](#finding) | [Whole blocks](../../claims/Yin_C_G0345_v270.md#rank) | I checked why a nonzero relation requires an entire block in its support. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked both signed alternatives for a reciprocal unit with no torsion quotient. |
| [Finding](#finding) | [Oriented selections](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and measure descent forcing the block products to be torsion at a record. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic squared-difference convention in Section 9 of v2. |
| [Finding](#finding) | [C1028 v24](../../claims/Yin_C_G1028_v24.md#statement) | I checked the ordinary value convention and the zero joint projective height of both displayed presentations. |
| [Finding](#finding) | [Gap estimate](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked the cut of a vanishing relation by exponents and the product formula for its nonzero partial sum. |
| [Finding](#finding) | [Gap decision](../../claims/Yin_C_G1028_v24.md#decision-uniform-count-of-separated-heights) | I checked the gap argument within the selected proof and used no height separation assumption. |
| [Finding](#finding) | [C1036 v11](../../claims/Yin_C_G1036_v11.md#statement) | I checked the exact-order power difference as motivation only. |
| [Finding](#finding) | [Interpolation decision](../../claims/Yin_C_G1036_v11.md#decision-support-at-the-exact-order) | I checked the scope of the preceding interpolation result as context only. |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#statement) | I checked (1) with trivial twists, the full degree range and the nontorsion product condition. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked field invariance of the minimum and the external inequality (5) in its own field. |
| [Finding](#finding) | [Degree cost](../../claims/Yin_C_G0933_v4.md#cost) | I checked the height growth and discriminant costs (6)–(8) for trivial twists. |
| [Finding](#finding) | [Fixed monomials](../../claims/Yin_C_G0933_v4.md#binomials) | I checked the conditional degree reduction and exclusion of (9). |
| [Finding](#finding) | [Fixed curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the edge coordinates, nonzero edge root and height comparison (10). |
| [Finding](#finding) | [Fiber dimension](../../claims/Yin_C_G0933_v4.md#fiber) | I checked (11)–(12), nonvanishing and the strict radical saving for the triple. |
| [Finding](#finding) | [Four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | I checked the exceptional polynomial, signed norm and order of limits for the uniform common-ideal bound. |
| [Finding](#finding) | [Common-ideal decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I checked the adopted uniform estimate and its external scope. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in C933 v4 for the two degree estimates on nontorsion units. |
| [Finding](#finding) | [Local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the full degree sum of Tag 09E8 used for the normalized prime weights. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I matched family 383, the pinned revision and the distinct statement and solution locators. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | I checked the order of quantifiers and specialization to identical fields for triples and quadruples. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | I checked the single degree division, finite minima and the test for unequal orders. |
| [Finding](#finding) | [Source evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the recorded external comparison scope and the unused minimality assertion. |
| [Finding](#finding) | [Solution declaration](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I matched lines 11–25 of the cited declaration through the source unit and R1818 at the recorded revision. |
| [Finding](#finding) | [C992 v28](../../claims/Yin_C_G0992_v28.md#precision) | I checked (6) for strictly sufficient depth with rational valuation at every prime, including two. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | I compared the prior coverage of the original labels, injectivity and degree in C901 v262. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the recorded reciprocal square-mass estimate and original embedding count for C855 v2. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked the recorded primary theorem inspection, external evidence, quantifiers and uniform common-ideal estimate for C933 v4. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the prior coverage of strict records and descent in C933 v35. |
| [Finding](#finding) | [R3408](Yin_R_G3408_v1.md#finding) | I checked the product formula and field extension coverage for C1036 v7. |
| [Finding](#finding) | [R3432](Yin_R_G3432_v1.md#finding) | I checked the scope of the gap estimate reviewed in C1028 v24. |
| [Finding](#finding) | [R2955](Yin_R_G2955_v1.md#finding) | I checked the coverage of the lifting identity in C992 v28. |
