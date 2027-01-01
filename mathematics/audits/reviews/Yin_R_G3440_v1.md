---
author: Yin
---

# Rational factors of signed binomial values on shrinking records

## Finding

I found no mathematical gap in the full argument of [C1036 v12](../../claims/Yin_C_G1036_v12.md#statement) at the stated input scope.
For a fixed list on the same root of each shrinking strict record, the quotient bounds are four entries with pairwise coprime oriented numerator moduli and twelve distinct oriented signed numerator exponents with arbitrary overlap.
For single binomials all signed exponents eventually agree, the rational height comparison (4) holds for equal pairs, and no two numerator moduli can be coprime infinitely often.
The eventual restrictions use $Y_i\to\infty$ and $b_i=o(Y_i)$ separately for every entry.
The existence of a single such factor and the unrestricted Lehmer problem remain open in this argument.

I completed this review for Sheng Yin at 2027-01-01T20:12 UTC as an isolated Codex reviewer outside proof development.
I verified the complete working file against SHA-256 `49628B679E085D0A06E10AFC4B7239A3CA5605B0D8151DCEA00C1FC7CA9BE75A`.
I formed my initial findings from the candidate, the mathematical portions of its cited inputs with assessment histories withheld, and the retained theorem declaration.
I then checked the applicable decisions, source evidence and prior findings at the interfaces below.
The initial review excluded proposer dialogue, earlier findings and author defenses.
The six earlier claim texts used for the proof and the directly cited literature records agree with local revision `ea6e864506bd02c998ea783d76eb270a063336f6` after newline normalization.
I checked C1036 v11 and C1028 v24 at their separately cited versions.
This finding covers the specified candidate and makes no Claim or Task decision.

### Records, height and products

The total measure includes the log absolute leading coefficient and every root with multiplicity.
Removing powers of $X$ preserves the Haar integral, and centered Jensen adds the interior corrections to the logarithm at zero, with integrable circle zeros contributing zero.
The coefficient bounds under the ceiling $\log 2$ give finiteness in bounded degree, hence $d\to\infty$.
Removing a zero root or retaining a factor of positive measure in a proper factorization would contradict strict decrease.
The nonzero constant coefficient has modulus at most $e^\mu<2$, so the roots are units.
Positive measure and irreducibility exclude torsion, and Smyth's strict threshold gives reciprocity on the tail.
If $L=\mathbb Q(\alpha^n)$ were proper in $\mathbb Q(\alpha)$, all extensions of an embedding of $L$ would give the same modulus of $\alpha$.
The relative norm $\gamma$ would therefore have positive total measure $\mu/[L:\mathbb Q(\gamma)]$ in lower degree, contradicting minimality even at equality.

With $v(p)=1$, multiplying $v$ by $e_v f_v\log p$ gives the ideal order times the log prime norm.
The local degree sum and extension counts preserve (5) and the minimum of two orders in (15) after normalization.
Each multiplier lies in $\mathbb Q(\alpha)$, so averaging its images uses every embedding with equal weight.
The two parts of the finite orders of a rational $c$ with $cz$ a unit cost at most $h(z)$ each by applying (5) to $z$ and $1/z$.
For equal pairs in (3) the product $(c_i/c_j)(\beta_i/\beta_j)$ is a unit, giving (4) for arbitrary shifts.

The raw unit estimate in C855 v2 counts both complex embeddings and gives $1/10\le d\sum_j\ell_j^2\le2d\mu^2$ since each sign contributes total absolute mass $\mu$.
This proves (6) for $h=\mu/d$.
The power degrees exclude torsion quotients of distinct conjugates, so the labels in C901 v262 are the original inverse pairs.
At ceiling one every block eventually has more than four labels.
In either coordinate description a relation supported on at most four labels is zero, since a nonzero relation would require a whole block.
Thus a product on two different labels is nontorsion and its signed vector determines the unordered pair even modulo torsion.
Galois stability and algebraic integrality give a monic integer polynomial with $D=\binom d2-d/2$ simple roots, each original index occurring $d-2$ times.
Consequently the polynomial discriminant is a nonzero rational integer even if $W$ factors.

### Radii and exponent gaps

Inversion preserves $L_{k,\tau}$ and reverses the linear term in $\ell$.
The average positive parts of the log moduli of $\beta$ and its inverse bound (7) by $2b$.
Taking the difference and the mean on inverse pairs gives both inequalities (9).
The bounds $e^u\pm e^{-u}$ give (8) by using the lower bound on $L$ itself for $u\ge\log 2$ and the positive part below this cutoff, including $\ell=0$.

A proper cancellation among the four labelled terms requires a cancelling pair.
An internal pair contradicts nontorsion and a mixed pair makes $c\beta$ a unit, forcing $Y\le b$.
At a positive gap the nonzero partial sum thus admits both estimates, even for negative shifts.
The partial sum's exponent contribution to the product formula is $(u_0-v_0)h$, and the coefficient maximum costs $h(c\beta)$ with an extra $\log 4$ at infinity.
The middle gap after centering is $\min(m,n)$ and changes by at most $|m-n-2a|$, including tied entries.
This proves (10).

After orientation $0\le\log|c|\le Y$.
For $m\ge n$ the lower estimate for $L_m$ above the cutoff and the upper estimate for $L_n$ give the excess bound preceding (11), with a trivial bound below the cutoff.
For $m<n$ that excess vanishes.
Using $(mh-Y)_+\le(m-n)_+h+3b+\log 4$ and $\mathbb ET=1$ gives $\mathbb E[(r_iT-1)_+]\le(5b_i+4\log 2)/Y_i$.
Taking the mean before the positive part yields $r_i\le1+o(1)$.
For (3) integrality at every prime of $B$ gives $\log B\le h(1/\beta)=b$, so $Y=\log|A|$ eventually in the displayed orientation.
The inverse-pair average, projection to the positive part and (8) then give $\mathbb E|mhT-Y|\le3b+\log 2$.
The same bound holds for $|mh-Y|$, proving (12) in mean absolute deviation with just one identity.

### The size of the powers and the external input

At $p\mid A_i$ the denominator of $c_i$ is a unit and the denominator binomial is integral.
Moving that binomial across the identity costs no negative order, and (3) needs only the unit shift.
The deficit in (13) is therefore bounded by the negative part of the corresponding multiplier order, also when $a_{ip}=0$ by integrality.
Its weighted sum for each conjugate is at most $b_i$.
The norm formula and $|z^m-\epsilon|\le 2\max(1,|z|)^m$ give (14).
The difference $\alpha_j^{2m_i}-1$ contains the signed factor, and taking the minimum for two conjugates loses at most the sum of their deficits.
This proves (15) with $Y_i-2b_i$.

Take $N=2m_i$ and choose the second conjugate outside the inverse pair.
The product condition in C933 v4 holds, the twists are one, $q=1$, $k=N$, and $0<dh\le1$ with full degree for every power.
Along $N\ge d^{1+\kappa}$ the uniform estimate gives $G=o_\kappa(Nh)$ and (11) or (12) gives $Nh=O(Y_i)$.
This contradicts (15) since $b_i=o(Y_i)$.
Taking $\kappa=1/2$ and using fixed list length gives $\max_i m_i=o(D)$.

I checked the varying-field argument for this use of C933 v4.
For $q=1$ the compositum with a fixed coefficient field has degree $D_E\ll d^2$ and normalized log discriminant at most $\log D_E+4(d-1)h+O(1)$ by the integral spanning products and the embedding determinant.
With $\rho=\kappa/(1+\kappa)$, Voutier's bound gives $Nh\ge 2N^\rho/\log^3(3d)$, so the cost with exponent $\rho/8$ is negligible.
For a fixed monomial equation, power preservation puts the monomial unit in a field of degree $O_c(d)$, so the same height bound excludes the equation.
For a fixed noncollinear factor, the edge specialization loses a power of the invertible second variable, leaving dimension at most $s-1$ on the fiber.
The filtration therefore costs at most $l(s-1)$ dimensions even for $s=1$.
The resulting auxiliary polynomial has degree below $s$ in the second variable, so elimination and the monomial exclusion ensure nonvanishing.
Its divisibility bounds the triple radical by $\nu h(x)+O(1)$ with $\nu<1$ and $Nh\ll h(x)+1$.
This contradicts the triple inequality for fixed sufficiently small error.
The rational inverse on the open set in the four-term argument makes the exceptional pullback nonzero, so this fixed-curve exclusion applies.
The four orders $t,t,s,s$ subtract the minimum in the height and charge at most $s+t-2\min(s,t)$ in the radical.
Keeping the signed norm logarithm at infinity gives the upper limit $2\varepsilon/(1+2\varepsilon)$ for $G/(Nh)$ before sending $\varepsilon$ to zero.

### Shared primes and the discriminant

For example, with $Y_*=\min_iY_i$ one may take $\eta=(\max_i b_i/Y_i+1/Y_*)^{1/4}$ and $Z=Y_*^{1/4}$.
Averaging (13) gives the deficit bound, so the discarded weight for entry $i$ is at most $b_i/\eta^2+Z^2\log Z=o(Y_i)$.
This uses the sum of weights above each prime and allows different retained sets there.
At a retained place at most $\eta d$ conjugates fail for each entry.
The intersection leaves at least $(1-t\eta)d$ indices and loses at most $t\eta d(d-2)$ products.
The depths are at least $1-\eta$ for $p>Z$ and exceed $(1-\eta)Z$ for $p\le Z$.
They therefore exceed both $v(2)$ and $1/(p-1)$ uniformly for large records.
Opposite signs at one exponent are incompatible at a common retained root.

Multiplication gives sign $+1$ on every retained product.
Bézout's identity for $g_v$ preserves the minimum depth because all factors are units, including those raised to negative powers.
At a product attaining $w_v$ one can apply (6) of C992 v28 simultaneously for all $u_{iv}$.
The prime-to-$p$ geometric sum is a unit, and in a $p$-th power the linear term has uniquely least order since $(p-1)w_v>1$.
Iteration gives (19) in ramified fields too.
For $p=2$ the direct calculation uses $w_v>1$ and is independent of the trace-period hypotheses.
As $v_p(u)/u\le1/p$, the extra ratio in (20) is at most $1/((1-\eta)Z)$ in both ranges.

The monic polynomials in ascending degrees give a triangular change of columns with determinant one.
The selected determinant squared contributes at least $2w_v\sum_{j=0}^{D_v-1}\lfloor j/g_v\rfloor$ to the order of the full discriminant since every omitted difference is integral.
After division by $D^2w_v/g_v$ the lower bound is at least $(D_v/D)^2-(1+2g_v)D_v/D^2=1-o(1)$ uniformly by (16).
The subset need only be chosen at that place.
The same rational integer $\Delta$ is used at every place.
By (19) the sum $\sum_{i\in I_v}\lambda_i a_{ip}/m_i$ is at most $(C+o(1))w_v/((1-\eta)g_v)$ with the error uniform over the allowed weights.
Summing once per place and applying (17) entry by entry proves (23) even for unrelated growth rates.
Coprimality gives singleton retained sets when nonempty.
For distinct signed pairs the surviving exponents are locally distinct, so the positive integers $u_{iv}$ are distinct and the reciprocal sum is at most $H_t$.

### The upper bound and the endpoints

Ordering by log modulus maximizes the determinant term with exponents in the same order, including ties.
Each index occurs $d-2$ times, so $\sum s_j=0$ and $2\sum(j-1)s_j=\frac12\sum_{j,k}|s_j-s_k|$.
The factorial cost divided by $h$ is $O(\log d/\sqrt d)$ by (6).
Each independent ordered pair avoids equality and inversion with probability $1-2/d$ and gives every admissible unordered pair twice.
Dropping both conditions costs at most $(1-2/d)^{-2}$ for the nonnegative difference.
Symmetry allows an independent sign even at $T=0$, and the scale $2h$ cancels the half in (24).
The four-term expectation is bounded by four, proving (25) with an additive vanishing error.

For $r_*=\max_i r_i$, the excess $(r_*T-1)_+$ is bounded by the sum of the individual excesses in (11).
Along a subsequence with $r_*\to r$, replacing $r_*$ by $r$ costs at most $|r_*-r|$ in mean since $\mathbb ET=1$.
For $r>0$ clipping costs $\mathbb E[(rT-1)_+]/r=o(1)$ per coordinate.
Separate convexity and independence then replace the clipped coordinates in the upper bound by independent endpoints with probability $r+o(1)$ of $1/r$.
For zero through four surviving signs the means of the absolute sums are $0,1,1,3/2,3/2$.
Their binomial average with scaling gives $F(r)=4-6r+6r^2-5r^3/2$, including $F(1)=3/2$.
At $r=0$ the direct bound four suffices.
Since $r^2(7-5r)\le2+20/27<4$, one obtains $(1+r)F(r)\le4$.
For (3) the replacement by ones costs at most $4\mathbb E|T-1|=o(1)$.

For quotients, (23) and $m_i h/Y_i\le1+r+o(1)$ force $t/C\le4$ on the selected sublist.
Five coprime entries violate this even with repetitions.
Thirteen distinct pairs violate it since $H_{13}=1145993/360360$ and $13-4H_{13}=25177/90090>0$.
Fixed original length preserves all limits under varying selections and inversion preserves both heights.

For two single binomials the normalized terms $Y_i/(m_i h)$ tend to one.
Whenever unit weights satisfy (22) with $C=1$, the lower bound $2-o(1)$ contradicts the upper bound $3/2+o(1)$.
Coprime entries including repeated pairs and opposite signs at equal exponents admit no shared retained place.
For unequal nondividing exponents both reduced exponents at a shared place are at least two, so their reciprocal sum is at most one.
For $m_2=k m_1$ with $k\ge3$, the weights $1-1/k,1$ work at shared and singleton places and give at least $5/3-o(1)$ even for varying $k$.
At $k=2$ these weights alone permit equality.
If $\epsilon_2=-1$, squaring the first congruence by factoring the difference of squares and using the second would force both $z^{2m_1}\pm1$ to have order greater than $v(2)$, an impossibility.
If $\epsilon_2=1$, division by the nonzero first binomial gives the opposite sign at $m_1$ with the difference of the shifts.
Since $Y_2/Y_1\to2$, the reduced rational quotient has height at least $Y_2-Y_1\sim Y_1$ and its multiplier costs at most $b_1+b_2=o(Y_1)$.
The equal-exponent exclusion applies regardless of common primes after reduction.
This exhausts the pair cases, and fixed length gives the simultaneous assertion, trivially for one entry.

### Source coverage and limits

I found the identifications and inspection scopes sufficient for the uses above.
Den09 supplies the integral normalization, Hay59 supplies centered Jensen, and Smy08 supplies the degree division for absolute height and the polynomial discriminant convention.
The endpoint qualification in the Smy71 inspection leaves the strict reciprocity implication intact.
The local degree and norm formulas use integer ideal orders before rescaling by ramification.
The ordinary presentations have nonzero rows at the chosen point and joint coefficient height zero because the nonzero coefficients are signs.
The exact-order question in C1036 v11 is context only.
The proof uses the cut estimate from C1028 v24 without a separation hypothesis on the heights.

I accept the equal-field specialization of Ope26u family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` for the use in C933 v4.
I read the solution declaration and the definitions listed below.
Taking both fields equal and the relative bound one eliminates the relative charge and leaves the absolute degree free.
The homogeneous polynomial precedes the degree exponent and the field, and only the triple case forces it to be one.
The tuple height has one division by the absolute degree and the radical counts each prime with unequal orders once.
I used the recorded source inspection and reported external comparisons at their stated scope.
I did not rebuild the formalization, replay the checkers, audit its transitive proof closure or independently reprove the classical source theorems.
I checked the cited project results at the indicated arguments and interfaces, retaining their underlying source and review limits.
No effective threshold, minimal exceptional set or new formal verification is asserted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v12 statement](../../claims/Yin_C_G1036_v12.md#statement) | I checked both fixed lists, orientation, multiplicities, growth assumptions and (4). |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v12.md#origin) | I distinguished the motivating interpolation problem from the hypotheses on multipliers. |
| [Finding](#finding) | [Conjugates and weights](../../claims/Yin_C_G1036_v12.md#inputs) | I checked the record tail, (4)–(6), the product polynomial and its discriminant. |
| [Finding](#finding) | [Exponent gaps and radii](../../claims/Yin_C_G1036_v12.md#radii) | I checked (7)–(12), including ties, inverse pairs, negative shifts and integrality. |
| [Finding](#finding) | [Power range](../../claims/Yin_C_G1036_v12.md#powers) | I checked (13)–(16), the two-conjugate deficit and uniformity in the original degree. |
| [Finding](#finding) | [Retained places](../../claims/Yin_C_G1036_v12.md#places) | I checked (17)–(20), common conjugates, signs, ramification and lifting. |
| [Finding](#finding) | [Finite determinant](../../claims/Yin_C_G1036_v12.md#determinant) | I checked (21)–(23) with one discriminant, shared primes and varying weights. |
| [Finding](#finding) | [Archimedean determinant](../../claims/Yin_C_G1036_v12.md#infinity) | I checked (24)–(27), conditioning, clipping, the polynomial bound and both endpoints. |
| [Finding](#finding) | [Quotient counts](../../claims/Yin_C_G1036_v12.md#counts) | I checked both subsequence selections and the strict harmonic inequality. |
| [Finding](#finding) | [Single binomials](../../claims/Yin_C_G1036_v12.md#one) | I checked all two-entry cases, including both signs at the doubled exponent. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1036_v12.md#limits) | I checked which existence and total measure questions the proof leaves open. |
| [Finding](#finding) | [C1036 v11 interpolation](../../claims/Yin_C_G1036_v11.md#statement) | I identified the ordinary power difference in the original order as motivation. |
| [Finding](#finding) | [C1036 v11 decision](../../claims/Yin_C_G1036_v11.md#decision-support-at-the-exact-order) | I checked the scope of the exact-order comparison only. |
| [Finding](#finding) | [C1028 v24 conventions](../../claims/Yin_C_G1028_v24.md#statement) | I matched ordinary values, Laurent term counts and the joint coefficient height. |
| [Finding](#finding) | [C1028 v24 cut](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked the product formula for a nonzero partial sum with signed integer exponents. |
| [Finding](#finding) | [C1028 v24 decision](../../claims/Yin_C_G1028_v24.md#decision-uniform-count-of-separated-heights) | I distinguished the local cut argument from the separated-height result. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C1036 v7 places](../../claims/Yin_C_G1036_v7.md#places) | I checked field extension, the weighted product formula and inversion of height. |
| [Finding](#finding) | [C855 v2 raw norm](../../claims/Yin_C_G0855_v2.md#statement) | I used the unit case of A at the original degree. |
| [Finding](#finding) | [C855 v2 reciprocal bound](../../claims/Yin_C_G0855_v2.md#argument) | I checked the unrotated integral germ and the reciprocal optimization through (SC15). |
| [Finding](#finding) | [C855 v2 normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I matched (SC17) and (SC20) to the sum over all embeddings in (6). |
| [Finding](#finding) | [C901 v262 hypotheses](../../claims/Yin_C_G0901_v262.md#statement) | I checked strict attainment at fixed ceiling one and the large-degree threshold. |
| [Finding](#finding) | [C901 v262 products](../../claims/Yin_C_G0901_v262.md#pairs) | I checked injectivity modulo torsion, integrality, squarefreeness, degree and incidence. |
| [Finding](#finding) | [C901 v262 decision](../../claims/Yin_C_G0901_v262.md#decision-pair-products-on-original-strict-records) | I verified coverage of the original pair products independently of the residue estimates. |
| [Finding](#finding) | [C933 v4 common ideal](../../claims/Yin_C_G0933_v4.md#statement) | I applied (1) with trivial twists, full power degrees and a nontorsion product. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked normalized ideal minima in extensions and the equal-field inequality (5). |
| [Finding](#finding) | [C933 v4 field cost](../../claims/Yin_C_G0933_v4.md#cost) | I checked that the cost in (8) is negligible in the two-generator field at the required scale. |
| [Finding](#finding) | [C933 v4 monomial equations](../../claims/Yin_C_G0933_v4.md#binomials) | I checked the conditional degree bound and height contradiction for (9). |
| [Finding](#finding) | [C933 v4 fixed curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the edge specialization and both height comparisons in (10). |
| [Finding](#finding) | [C933 v4 interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | I checked the dimension loss, nonvanishing and strict triple radical bound. |
| [Finding](#finding) | [C933 v4 quadruple](../../claims/Yin_C_G0933_v4.md#four-terms) | I checked the exceptional polynomial, signed norm and order of limits for (1). |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I verified the selected uniform estimate and its external input scope. |
| [Finding](#finding) | [C992 v28 lifting](../../claims/Yin_C_G0992_v28.md#precision) | I checked the local calculation (6) at strict depth, including the dyadic case. |
| [Finding](#finding) | [Den09 Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I matched Section 1 of v1 to natural logarithms and probability measure. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and circle roots. |
| [Finding](#finding) | [Den09 height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the degree factor is present in the candidate. |
| [Finding](#finding) | [Hay59 centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | I matched Part I, Section 1.2, (1.2) and the boundary-zero justification. |
| [Finding](#finding) | [Smy08 absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 convention for units and reduced rational numbers. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I applied the published theorem on page 169 below the strict multiplicative threshold. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of pages 169–175 and the qualification of the coefficient lemma. |
| [Finding](#finding) | [BGH21 local orders](../literature/BGH21/Yin_U001.md#normalization) | I matched Section 2 of v5 to the conversion from integer orders to rational valuation units. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial convention around (33) for monic squarefree products. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I identified family 383, the stated revision and the separate solution entry. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | I checked the equal-field specialization for triples and quadruples with relative degree one. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | I checked the signed finite minimum, complex multiplicities and single charge at unequal orders. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | I retained the reported comparison scope and its limits on replay and proof inspection. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I read lines 11–25 of the declaration of OAI.NumberTheory.Vojta.Unbounded.sharp_higher_abc and its proof term. |
| [Finding](#finding) | [Ratio field](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | I checked the definition and quantifier order in lines 11–30. |
| [Finding](#finding) | [Field costs](../../literature/pdf/Ope26u/FieldTerms.lean) | I checked the base cost and relative charge in lines 13–22. |
| [Finding](#finding) | [Field discriminant](../../literature/pdf/Ope26u/Statements.lean) | I checked division by absolute degree in lines 188–189. |
| [Finding](#finding) | [Projective normalization](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | I matched lines 12–22 to the height and radical in C933 v4. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | I checked the degree and nontorsion assumptions of Corollary 2 in C933 v4. |
| [Finding](#finding) | [Local degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09E8 for all prolongations in number fields including ramification. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding weights and norm identity (16) underlying (5). |
| [Finding](#finding) | [C901 v84 block size](../../claims/Yin_C_G0901_v84.md#statement) | I checked the fixed-ceiling bound on the number of blocks in the original degree. |
| [Finding](#finding) | [C901 v84 relations](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two possible kernels on signed coordinates. |
| [Finding](#finding) | [C345 v270 labels](../../claims/Yin_C_G0345_v270.md#statement) | I checked the block hypothesis for singleton torsion-quotient classes. |
| [Finding](#finding) | [C345 v270 support](../../claims/Yin_C_G0345_v270.md#rank) | I checked why a nonzero relation requires an entire block in its support. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior check of the record and norm descent in C933 v35. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I compared the extension and height conventions in C1036 v7. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked coverage of the raw unit bound and the stated capacity and Hankel inputs. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | I matched the inspected original pair products and block hypotheses in C901 v262. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I checked prior coverage of (1) in C933 v4 and the limits of the external evidence. |
| [Finding](#finding) | [R2955](Yin_R_G2955_v1.md#finding) | I distinguished the trace hypotheses from the local power calculation in C992 v28. |
| [Finding](#finding) | [R3433](Yin_R_G3433_v1.md#finding) | I checked the scope of the nonzero cut and raw norm arguments in C1028 v24. |
