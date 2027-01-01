---
author: Yin
---

# Numerator primes, pair products and lifted orders in C1036 v13

## Finding

At 2027-01-01T20:26 UTC I found **no mathematical gap in the stated intermediate results** of [C1036 v13](../../claims/Yin_C_G1036_v13.md#statement).
I reviewed the entire working file for Sheng Yin in a fresh, isolated agent context with no role in developing the proof.
The SHA-256 of the reviewed bytes is `85862C86F7C77C092BB7BFF0AE5847F014CDD1F57F5F21C0383FA0306EE5CEAB`.
I formed my initial findings from the candidate and the mathematical bodies of its inputs with assessment histories withheld.
I then checked the relevant decisions, the scalar definition located after the history in C251 v1, the cited source evidence and the applicable parts of earlier input reviews.
I received no proposer discussion or defense.
The nine direct Claim inputs and the six cited literature units match the local files at `fe88bf32525f5681d2ba87e8424fb9c196d1f4b5` byte for byte.
I used the established inputs at the scopes below and checked the deductions in v13 independently of v12.
The count in C1028 v25 bounds the size of a set and supplies no existence assertion.

### Records and heights

After removing the monomial at zero, I applied the centered Jensen formula to add the interior corrections to the logarithm of the modulus of the remaining constant term.
Boundary logarithms are integrable and the result includes $\log|a_F|$ and every root with its multiplicity.
The coefficient bounds at measure at most $\log 2$ give finiteness in bounded degree, hence $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations by additivity and nonnegativity.
The nonzero constant coefficient has modulus at most $e^\mu<2$ eventually, so the roots are units.
Positive measure excludes torsion and Smyth applies once $e^\mu$ is below the real root greater than one of $X^3-X-1$.
This gives reciprocity with no fixed point of inversion.
For $L=\mathbb Q(\alpha^n)$, all extensions of a given embedding of $L$ give the same modulus of $\alpha$.
Thus the norm to $L$ has positive total measure $\mu/[L:\mathbb Q(N_{K/L}\alpha)]$ and would violate strict decrease if $L$ were proper.
This proves distinctness for every positive power, even for exponents varying with the record.

The equality forces $\beta\in K$, and every embedding of $K$ occurs equally often on extending to $E$.
With $v(p)=1$, the integer order is $e_v v(x)$ and the log ideal norm of the prime is $f_v\log p$.
Their product divided by $[E:\mathbb Q]$ gives exactly $\omega_v v(x)\log p$, also for a minimum of two orders.
The degree sum gives total weight one above $p$, and both complex embeddings contribute at infinity.
Taking the logarithm of the absolute norm for a quotient of algebraic integers gives the stated product formula and inversion symmetry of height, including denominators.

At a numerator prime each binomial order is $a_p+v(\beta_i)$.
The minimum coefficient valuation of the rational norm polynomial $\prod_i(1+\beta_i X)$ is $\sum_i\min(0,v(\beta_i))$ because after scaling the factors their reductions have nonzero product.
Hence $D_p$ is independent of the chosen place, even with repeated images of $\beta$ or ramification.
Averaging and using conjugacy gives $\sum_{p\mid A}D_p\log p\le b_f$.
At denominator primes every $v(\beta_i)\ge v_p(B)$, so $\log B\le h(1/\beta)=b=o(Y)$ forces $Y=\log|A|$ eventually.

### Radial concentration and the square norm

The inverse pair cancels $a$ exactly.
For $w_i>Y$, the reverse triangle inequality gives $L_i\ge w_i+\log(1-e^{-2w_i})\ge w_i-\eta_Y$.
Using $\log|c|\le Y$ and averaging the two positive parts gives the upper tail bound even without a small multiplier.
The norm of the integral binomial gives a mean logarithm at least $Y-b_f$ by the deficits and at most $mh+\log 2$ by the triangle inequality.
Since $\mathbb Ew_i=mh$, these bounds prove (2), $mh\sim Y$ and $\mathbb E|w_i-Y|=2\mathbb E(w_i-Y)_++Y-mh=o(Y)$.
Division by $mh$ gives the asserted convergence of $T_i$ in mean absolute deviation.

For these reciprocal units C855 v2 gives $d\sum_i u_i^2\ge 1/10$ with all embeddings counted.
In its reciprocal calculation the choice $t=1/d$ at one rotation gives $10\sum_i(u_i)_+^2\ge1/(2d)$, and reflection doubles the sum of squares.
The normalization in v13 gives exactly $4\mu^2\mathbb ET_i^2$.
In the test list $H/d=\log d/\sqrt d\to0$, so the smaller entries are eventually positive.
The two increases cancel the total decrease, the mean absolute deviation is $4H/d$, and the two large entries contribute at least $8\mu^2 H^2/d=8$ to the normalized square norm.
Both multiplicities are even, permitting the stated signs.
This checks only the numerical constraints.

### Exponent range and external theorem

For a conjugate outside the inverse pair, torsion of its product with $\alpha$ would identify two conjugates after a positive power.
At $N=2m$ the other signed factor is integral, so the two numerator losses in the minimum cost at most $2b_f$ after weighting.
This gives common ideal weight at least $Y-2b_f$.
On a subsequence with $N\ge d^{3/2}$, C933 v4 applies with $\kappa=1/2$, $\rho=1/3$, $q=1\le N^{1/24}$, $k=N$ and both twists one.
Its units have $0<dh\le1$ and the required power degrees.
The common weight is invariant under extension from the two-generator field to the splitting field.
The estimate $o(Nh)=o(Y)$ contradicts the lower bound, giving even $2m<d^{3/2}$ eventually.

I checked the uniformity of the argument supplying this estimate.
For each fixed auxiliary field the compositum degree is $O(d^2)$ and the integral spanning products give normalized log discriminant $O(1+\log d)$ by the row norm bound and $dh\le1$.
With rate $1/24$ the cost is $O(N^{1/18}(1+\log N))$, negligible against $Nh\gg N^{1/3}/\log^3(3N)$ by Voutier.
A fixed monomial relation would put the underlying nontorsion monomial in a field of degree $O_c(d)$ by power stability, contradicting the same height bound for its fixed powered value.
Here equal heights reduce torsion relations to the excluded quotient or product cases.
For a fixed irreducible factor with a two-dimensional Newton polygon, the edge substitution gives a nonzero specialization divisible by the second variable.
Inverting that variable leaves fiber dimension at most $s-1$, hence at most $l(s-1)$ through depth $l$.
In the notation of C933 v4 the rectangle has $s(b+1)>l(s-1)$ monomials, and the auxiliary polynomial has degree less than $s$ in the second variable.
Irreducibility then permits elimination of that variable, and the fixed monomial exclusion prevents the first coordinate from being a root of the resulting nonzero polynomial.
Divisibility outside the fixed bad primes then bounds the triple radical by $\nu h(x)+O(1)$ with $\nu<1$.
The inverse monomials and the root bound give $Nh\ll h(x)+1$, so choosing $(1+\varepsilon')\nu<1$ excludes the curve.

For the four terms in C933 v4 the substitution $X=-a_1/a_2$, $Y=-a_3/a_4$ recovers a common nonzero multiple of the tuple on the stated open set.
Thus the homogeneous exceptional equation pulls back to a nonzero polynomial for each fixed $\varepsilon$.
Integer orders $t,t,s,s$ charge the radical by at most $s+t-2\min(s,t)$.
Keeping the signed logarithm of $|1-X|$ at infinity gives the lower height $L_X+Nh-G$.
With $L_X,L_Y\le Nh+\log 2$ this gives $\limsup G/(Nh)\le2\varepsilon/(1+2\varepsilon)$ before sending $\varepsilon$ to zero.

### Source evidence

I found the source identifications and evidence sufficient for these uses.
I used the cited audits for Den09, Hay59, Smy08, Smy71 and BGH21, and Voutier at the recorded statement scope.
The root sum is the Jensen deduction in the Den09 unit.
The Hay59 inspection covers the centered formula and boundary argument, and the Smy71 inspection covers the published proof with the unused constant endpoint separated.
I did not re-audit those original proofs.

I accept the equal-field specialization of Ope26u, family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the documented external theorem scope.
I compared `sharp_higher_abc` in the solution with the specification, the definitions and the immediate Jacobian implication.
For triples and quadruples take $n=2,3$ and relative bound one.
The identity extension has ratio field of relative degree one and zero relative ramification charge even at absolutely ramified primes.
The absolute degree is free to vary.
The polynomial precedes the rate and field, equals one for triples and tests the first three coordinates for quadruples.
The constant precedes the fields.
The tuple logarithm counts complex multiplicities and subtracts the finite minima with a single division by the degree.
Each unequal-order prime contributes its log norm divided by that degree once.

I verified that the two retained challenge files have identical SHA-256 digests.
The challenge has a placeholder at line 64 and the solution supplies `HigherAbc.of_relativeJacobian relativeJacobianBound` at line 25.
The published configuration allows `propext`, `Quot.sound` and `Classical.choice`.
The judge log records five kernel acceptances, and the standalone log records separate exports and a successful comparison with package warnings.
The report distinguishes successful module replays from a bundled reader unable to read the export.
The reported rejection of `MinimalFourTermException` has no bearing on the polynomial existence used here.
I did not rebuild the project, replay the checkers or audit the transitive proof closure.

### Discriminants and shorter exponents

In the kernel estimate each frequency is nonnegative by the integral of squares in C147 v272.
At depth $1/n$ absolute convergence allows summation, the diagonal costs at most $n\log(2n)$ and the off-diagonal depth costs at most $n$.
The ordered log distances give $\log|\operatorname{disc}U|$, and $\sum s_i=0$ removes the linear part of the maxima.
This also works for a reducible squarefree unit polynomial.
For $r=m/q$, independent signs conditional on magnitudes give $m\mathbb E|u_i-u_j|/2=\mathbb E\max(w_i,w_j)$, including roots on the unit circle.
Bounding the maximum by $Y$ plus both excesses proves (3).

The column of index $j$ is monic of degree $j$, preserving the determinant.
At depth $t$ the least cost uses the first $N(t)$ indices.
For $N=ls+u$ with $0\le u<s$, twice their cost is $sl(l-1)+2lu=N^2/s-N+u(1-u/s)$.
Integrating the truncated orders gives a lower bound for each term, including vanishing terms, and the ultrametric inequality preserves it.
Squaring accounts for the factor two.
Using $s=q/k$, $rs=m/k$ and $(N/d)^2\ge2N/d-1$ gives (4) with error at most $qa_p/d$.

The geometric scalar exponent is the least common multiple of the ratio orders, hence prime to $p$, including the singleton case.
For $p\nmid m$ in the first set, any prime $\ell\mid m/n_p$ gives a common reduced power equal to its inverse.
At odd $p$ this determines a sign.
Compatible signs give a unit complementary factor since $p\nmid\ell$, and incompatible signs give $D_p=a_p$.
For unramified odd $p\mid m$, positive order of $x^p-\epsilon$ forces $x\equiv\epsilon$.
The order $t=v(x-\epsilon)$ is then integral and at least one in each conjugate field.
The linear term has order $1+t$, strictly below both $1+2t$ and $pt$.
Thus $C=\max(1,a_p-1)$ preserves or decreases the deficit, including $a_p=1$ and zero orders.

When $C\ge2D_p$, the improved terms are at least $2(a_p-2D_p)$ or $3(C-2D_p)$ respectively.
Both dominate $3a_p/2-6D_p$.
Otherwise $C\ge a_p/2$ makes the target nonpositive.
The baseline $k=1$ covers every other numerator prime, including two.
Summation against $\log p$ and (3) give (5) with losses $12b_f+4b_\infty\le12b$ and the error $2q(1+\log(2d)+Y)/d$.
Six greedy groups would have product greater than $d^{3/2}$ by pairing successive groups, and three distinct factors above $\sqrt d$ would do the same.
For each of at most four large factor and sign choices the nonzero norm counts all $d$ images, bounding the selected weight by twice its deficit sum plus $2mh/\sqrt d+2\log 2$.
Together these estimates prove (1), since $b=o(Y)$ and $\log(2d)/\sqrt d=o(1)$.
The extra congruence $\alpha^m-\epsilon\in A\mathbb Z[\alpha]$ gives $n_p\mid m$ on every reduced root.
Squarefree reduction forces inertia to fix every root at any extension of the prime, so each ramification index in $K$ is one.
This proves the stated odd-prime consequence with denominator $Y$.

### Pair products and the finite field boundary

At ceiling one the fixed block result applies to the original inverse pairs because power stability excludes distinct conjugates with torsion quotient.
In the oriented case every nonzero relation contains an entire block of size $d/(2u)>4$ eventually, and the other case has zero kernel.
A pair gives a nonzero signed vector on two labels and a collision would give a relation on at most four.
Equality of the vectors recovers the unordered pair.
Galois stability gives the monic integral squarefree polynomial with $D=\binom d2-d/2$ roots and $d-2$ occurrences per original index.

For four independent indices the probability that both ordered pairs are admissible is $(1-2/d)^2$.
Conditioning gives independent uniform unordered pairs, allowing overlap between pairs.
Dropping the conditioning in the nonnegative numerator leaves the factor $mh/(1-2/d)^2$.
Replacing the four magnitudes by one costs at most $4\mathbb E|T_i-1|$.
The absolute sign sum averages $(2\cdot4+8\cdot2)/16=3/2$, and $m\log(2D)/D=o(1)$, proving (7).

The $m_p$-th roots reduce bijectively by separability, so exactly the factor at the lift of $y^{s_p}$ accounts for the positive order in class $y$.
The determinant there has count $Df_{p,y}$ and coefficient $m/s_p=m_p$ after scaling.
The class sizes sum to at most $D$, giving error $ma_p/D$ even for $p\mid m$.
The pair deficit is at most the sum of its two original deficits because $\epsilon^2=1$.
Averaging costs $(d-2)dD_p/D=2D_p$.
Expanding the square therefore contributes at most $-a_p+4D_p$ beyond the quadratic term.
Summing gives $(3/2+o(1))Y-Y+4b_f+mY/D$, proving (6).

At full precision the frequencies have mass one at every depth, so the integrand is at least $m_p/R_p-1$.
For a single prime power the depth times $\log p$ is exactly $Y$, giving the fraction $2/3-o(1)$.
For odd squarefree reduction (1) forces $n_p=m$ eventually and thus $m_p=m$.
In the boundary sequence the order of two divides the odd prime $m$ and exceeds one.
The $d$ signed exponents are distinct modulo $m$ eventually and the ratio with exponent two still has order $m$.
Every pair exponent lies in $[-d,d]$, so support is at most $2d+1=o(m)$.
This tests the period condition alone.

### Orders beyond the initial precision

In the free order $R$, raising $\alpha^T$ to the $p$th power adds one level and preserves the first nonzero residue after division, since $p$ is odd.
An exponent prime to $p$ acts on that residue by an invertible scalar.
Reduction forces a multiple of $T$, giving exact order $L=Tp^{e-s}$.
The nonzero integral norm gives $Th\ge s\log p-\log 2$.
Writing $j=e-s\ge1$, the factor $p^js/(s+j)$ increases with $j$ and dominates both $p/2$ and $3^j/(1+j)$.
The remaining factor is bounded below by $1-\log 2/\log 3>0$.
On any subsequence with bounded lower estimate, $p,j$ stay bounded and $e\log p\to\infty$ forces $s\to\infty$.
Since $p^j\ge3$ and $s/(s+j)\to1$ there, the lower limit of $Lh/Y$ is at least three.

For every shift the upper part of (2) now gives $h(\beta_a)\ge Lh-Y-\eta_Y$ with the same error.
This justifies the infimum before the lower limit and proves the constant two.
The pole parameter gives $G(\alpha(1+t))/t\to\alpha^L-1\ne0$, hence coefficient $1/M$.
The triangle inequality gives $I(G)\le h+2\log 2$, and the logarithmic singularities are integrable.
For the monomial, integrality of $\beta_a$ and constant modulus at each embedding give $I(F)=h(\beta_a)$.
Thus $J(F)\ge(2-o(1))Y$ uniformly.
General interpolation and $e\le s$ remain outside that exclusion.
The estimates leave open the supply of ordinary values with dispersed residues and full period.
This finding gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1036_v13.md#origin) | I separated the comparison and v12 provenance from the proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v13.md#statement) | I checked all varying parameters, the two prime sets, the single prime power consequence and the separate lift hypotheses. |
| [Finding](#finding) | [Records and places](../../claims/Yin_C_G1036_v13.md#inputs) | I checked power degrees, the finite deficit identity, ramification weights and the denominator bound. |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G1036_v13.md#radii) | I verified shift cancellation, (2) and convergence in mean absolute deviation. |
| [Finding](#finding) | [Square norm](../../claims/Yin_C_G1036_v13.md#square) | I checked the normalization, both multiplicities and the limiting numerical example. |
| [Finding](#finding) | [Exponent range](../../claims/Yin_C_G1036_v13.md#scale) | I verified the two conjugates, doubled power, ideal minimum and uniform contradiction. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G1036_v13.md#upper) | I checked the ordered discriminant, radial coefficient and (3) for every positive divisor. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1036_v13.md#columns) | I verified triangularity, the floor sum, truncation and the scaling in (4). |
| [Finding](#finding) | [Shorter powers](../../claims/Yin_C_G1036_v13.md#shorter) | I checked both prime cases, the depth endpoints and each weighted loss in (5). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G1036_v13.md#groups) | I checked both product thresholds, the norm sums and the squarefree consequence of (1). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G1036_v13.md#pairs) | I verified distinctness, conditioning, the sign average, local classes and the expansion in (6) and (7). |
| [Finding](#finding) | [Support](../../claims/Yin_C_G1036_v13.md#support) | I checked the full precision bound and the finite field sequence with small support. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G1036_v13.md#lift) | I checked the exact order, both lower limits, uniformity in the shift and the integral comparison. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1036_v13.md#limits) | I checked the remaining quantifiers on congruences, periods and interpolation. |
| [Finding](#finding) | [C1028 v25](../../claims/Yin_C_G1028_v25.md#statement) | I checked the ordinary value count in (3) as context only. |
| [Finding](#finding) | [C251 v1](../../claims/Yin_C_G0251_v1.md#scalar-period-jordan-formula) | I used the least scalar exponent on distinct geometric roots before the Jordan factor. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, reciprocity and the degree drop by a relative norm. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked extension weights, the product formula and the equality of inverse heights. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I matched (SC17) and (SC20) to a nontorsion unit of degree d. |
| [Finding](#finding) | [C855 v2 reciprocal bound](../../claims/Yin_C_G0855_v2.md#argument) | I checked the one-rotation specialization and the minimization in (SC9) and (SC14) through (SC15). |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#statement) | I used (1) at the doubled exponent with trivial twists and a nontorsion product. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I matched ideal minima under extension and the external inequality (5). |
| [Finding](#finding) | [C933 v4 field cost](../../claims/Yin_C_G0933_v4.md#cost) | I checked the field degree, discriminant and height estimates at $u=1/24$. |
| [Finding](#finding) | [C933 v4 monomials](../../claims/Yin_C_G0933_v4.md#binomials) | I checked the conditional degree estimate excluding a fixed monomial value. |
| [Finding](#finding) | [C933 v4 curves](../../claims/Yin_C_G0933_v4.md#curves) | I checked the edge specialization and height comparison in (10). |
| [Finding](#finding) | [C933 v4 interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | I checked the quotient dimension, nonvanishing and strict triple radical saving. |
| [Finding](#finding) | [C933 v4 quadruple](../../claims/Yin_C_G0933_v4.md#four-terms) | I verified the exceptional equation, the signed norm and the order of limits. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I confirmed selection of this proof of (1) with its stated external reliance. |
| [Finding](#finding) | [C933 v231 lists](../../claims/Yin_C_G0933_v231.md#weights) | I checked the ordered sum and squared weights for a list of unit weights. |
| [Finding](#finding) | [C933 v231 estimate](../../claims/Yin_C_G0933_v231.md#radial) | I checked (7) at common depth for both root lists. |
| [Finding](#finding) | [C147 v272](../../claims/Yin_C_G0147_v272.md#proof) | I verified positivity in (7) and the diagonal and off-diagonal comparisons. |
| [Finding](#finding) | [C901 v262 inertia](../../claims/Yin_C_G0901_v262.md#depth) | I checked the individual ramification index bound at every prime over a squarefree reduction. |
| [Finding](#finding) | [C901 v262 products](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the ceiling one specialization, signed labels, degree and incidence counts. |
| [Finding](#finding) | [C901 v84 hypotheses](../../claims/Yin_C_G0901_v84.md#statement) | I matched the record and block size threshold used by C901 v262. |
| [Finding](#finding) | [C901 v84 coordinates](../../claims/Yin_C_G0901_v84.md#modules) | I checked how the two kernel descriptions exclude support on four labels. |
| [Finding](#finding) | [C1036 v11 order](../../claims/Yin_C_G1036_v11.md#order) | I verified the least exponent in the original order at odd primes. |
| [Finding](#finding) | [C1036 v11 interpolation](../../claims/Yin_C_G1036_v11.md#statement) | I matched the Laurent numerator, coefficient field, pole coordinate and integral definitions. |
| [Finding](#finding) | [C1036 v11 comparison](../../claims/Yin_C_G1036_v11.md#heights) | I checked the first inequality of (6) including the two factors of the denominator. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I used Section 1 on pages 1–2 for natural logarithms and probability Haar measure. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR edition, Part I, Section 1.2, pages 3–4, (1.2) with the boundary argument. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched Sections 1–4, pages 322–327, to the primitive minimum and absolute height. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Smy71 proof evidence](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the published proof inspection on pages 169–175. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I converted the integer orders and ideal norms in Section 2, page 4, to valuations normalized on rational primes. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum at Tag 09E8 used in C933 v4 for arbitrary finite separable extensions. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 on page 4 at statement scope for the height growth in C933 v4. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I checked the family 383 revision and the two distinct declaration files. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | I verified the identity extension, uniform field quantifier and exceptional equation in (1). |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | I matched the tuple height and radical in (2) to the retained definitions. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked the immediate proof interfaces, comparison reports and limits of acceptance. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I checked the quantifiers and proof term of sharp_higher_abc on lines 11–25. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | I compared the definitions and specification on lines 9–64 with the solution and the checked copy. |
| [Finding](#finding) | [Ratio field](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | I checked the relative degree and the first coordinates on lines 11–30. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | I checked the cost and relative charge on lines 13–22. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | I checked the normalization on lines 188–189. |
| [Finding](#finding) | [Tuple data](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | I checked the degree division and unequal valuation test on lines 12–22. |
| [Finding](#finding) | [Implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | I read lines 18–30 for the reduction from the relative Jacobian bound. |
| [Finding](#finding) | [Proof input](../../literature/pdf/Ope26u/RelativeJacobian.lean) | I checked the immediate transfer in lines 10–12. |
| [Finding](#finding) | [Mathlib edition](../literature/The26c/readme.md#edition) | I checked the pinned height conventions in Basic and NumberField against the manifest. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | I checked the retained challenge, configuration, judge and standalone logs for SharpHigherABC. |
| [Finding](#finding) | [MIT report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | I checked the solution identity, comparison results and reader limitation in the report dated 12 December 2026. |
| [Finding](#finding) | [R525](Yin_R_G0525_v1.md#current-lattice-profile-finding) | I checked the self-review scope on the semisimple period only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the strict record and norm descent checks for C933 v35. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I compared the local scaling and product formula checks for C1036 v7. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the independent evidence for the integral germ and reciprocal square bound in C855 v2. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | I compared the C933 v4 source checks, curve exclusion and four-term bound. |
| [Finding](#finding) | [R2818](Yin_R_G2818_v1.md#finding) | I checked the review scope for the kernel in C933 v231. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | I compared the common-depth kernel calculation in C147 v272. |
| [Finding](#finding) | [R562 v1144](Yin_R_G0562_v1144.md#finding) | I checked the prior coverage of the two record coordinate kernels in C901 v84. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | I checked the evidence for injectivity and individual inertia orbits in C901 v262. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I compared the exact order and integral estimates used from C1036 v11. |
