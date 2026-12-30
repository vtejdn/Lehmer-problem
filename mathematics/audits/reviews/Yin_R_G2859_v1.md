---
author: Yin
---

# Independent review of strict contraction and arithmetic tests for Szegő composition

## Finding

At 2026-12-30T10:42 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0999_v8.md#statement) or the complete argument of Yin_C_G0999_v8 under its stated hypotheses.
I checked the 34,172-byte working file with SHA-256 `39E5BF8784DE2536D33E153D94B0E221EF7409400158E3DE89CADB93491E60B4`, including (1)–(15), the application to strict records and the scope of the final limitations.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the fixed candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I received the scope and requested tests without proposer discussion, defenses or prior verdicts.
I then compared the cited decisions, source evidence and review findings with the interfaces used here.

The [pencil objective](../../strategies/Yin_S_G0068.md#mechanism) supplies context only.
The strict contraction and the coefficient bounds give necessary restrictions on the proposed outputs.
The two units give outputs on a line with small measures at all embeddings, and the denominator estimate excludes integrality of either output for small enough $\mu$.
Existence of a suitable integral pencil for general shrinking records remains open in this argument.
This finding concerns the intermediate Claim alone and makes no Task assessment.

### Composition and extremal directions

Reciprocity and the binomial symmetry give both end coefficients one and make the output reciprocal.
Taking logarithms of the unsigned multiplier bound gives (8) because all three polynomials in each application are nonzero.
Thus $0\le m(B)\le m(R)+m(K)=\mu$, with the lower bound from monicity.
In (9) the elementary symmetric polynomial of degree $l$ in the $c_\nu z$ equals $r_l z^l$, giving exactly one binomial denominator.
For the open disk choose $r>1$ with $r\max_i|w_i|<1$.
Both normalized inputs have constant one and no interior zero, including any degree loss from $w_i=0$.
Their composition has constant one and measure at most zero, so centered Jensen excludes all interior zeros.
Evaluation at $1/r$ cancels every factor $r^l$ and gives the asserted nonvanishing for every remaining degree, including odd degrees.

With $m$ free slots the common partial derivative on the diagonal is $Q'/m$.
Since each slot is affine, (10) is exact.
The coefficient of $z^{m-1}$ is $a(u-\sum_i\gamma_i/m)$ and vanishes only for the pure power at $u$.
For $|z|\ne1$ the circle of possible reciprocals $w=1/(z-\gamma_i)$ has center $\bar z/(|z|^2-1)$ and radius $1/\bigl\lvert |z|^2-1\bigr\rvert$.
The equation for a zero requires their mean to equal the point $1/(z-u)$ on that same circle.
Equality after centering forces all $\gamma_i=u$, accounting for the only identically zero specialization.
Every nonzero result therefore has degree $m-1$, unit circle roots and nonzero constant coefficient.

For $m\ge3$ a new pure power with root $v\ne u$ would lift to $A(z-v)^m+D(z-u)^m$ because the kernel of (10) is spanned by $(z-u)^m$.
A nonpure input of full degree forces $AD\ne0$ and $A+D\ne0$.
All $m$ solutions of $w^m=-D/A$ are distinct and avoid $0,1$, so each lifts to a finite root distinct from $u$ under $w=(z-v)/(z-u)$.
Conjugation on the unit circle gives $\bar w=(u/v)w$, allowing at most two points of that modulus.
Thus a first pure power at such a step has root $u$.

Reciprocity lets the $c_\nu$ run through the negatives of all roots of $R$.
At $|z|=1/\rho$ every boundary argument comes from a simple root of $P$ since $\rho>1$ and the padding has only torsion roots.
Ties give distinct arguments, and their inverse partners account for another $b$ roots, so $1\le b\le N/2$.
A nonpure real kernel starts with at least two distinct roots.
Whenever two or more boundary arguments remain, the degree is at least $N-b+2\ge3$.
Once a pure power occurs, each later boundary slot multiplies it by a nonzero difference of distinct arguments and lowers the exponent by one.
At the last boundary step the linear polynomial obtained from a nonpure quadratic needs only to have its root on the circle, since all remaining slots are interior.
This also settles $N=2$, when $b=1$.
The residual degree is $N-b\ge1$ and the open disk calculation applies.
Reciprocity excludes the outer boundary and exterior as well.
A real monic pure power here has root $1$ or $-1$, giving $R(-X)$ or $R(X)$ and attaining both radii even if the two polynomials coincide.

### Angular estimate and embeddings

Conjugate nonreal roots pair, and constant one and even degree give even multiplicities at both real endpoints.
Each pair contributes a factor $(1+X)^2-sX$ with $s=2+2\cos\theta$.
For a phase $u\ne-1$ on the circle, $K_++uK$ and $R+uB$ have constant $1+u$.
The phase mean is the logarithm of the maximum modulus by the linear factor formula away from finitely many common zeros.
The positive part is bounded on the product of circles and the phase mean dominates the integrable logarithm of the first polynomial.
These facts control the negative part and justify exchanging the integrals even when the omitted phase gives the zero polynomial.
Linearity and (8) now give the first inequality in (2).

Factoring $|K_+|$ out of the maximum gives $h(K_+,K)=\int\log^+|K/K_+|\,d\nu$ because $m(K_+)=0$.
Each factor is bounded in modulus by $1+s/|1+X|^2$ away from $-1$.
On the circle the numerator after clearing this denominator is $|X^2+(2+s)X+1|$.
The larger root modulus is $(2+s+\sqrt{s^2+4s})/2$, whose logarithm is $2\operatorname{arsinh}(\sqrt s/2)\le\sqrt s$.
This includes $s=0$ and $s=4$ and permits averaging separate kernel choices over all embeddings with complex conjugates counted separately.

An embedding sending a shared root of $P$ to an outermost conjugate extends to the compositum with $F$.
Its restriction to $F$ selects an available realization even when $F$ meets the root field nontrivially.
Attainment forces the embedded output to equal a rational $R(\varepsilon X)$, so injectivity gives the same polynomial over the original field.
The roots of $P$ are nontorsion by irreducibility and positive measure.
Consequently a common root for the negative sign must come from $P(-X)$, and monicity, even degree and irreducibility give exactly (3) in both directions.
Degree preservation for squares excludes a pair $\alpha,-\alpha$ by the loss of distinct images on squaring.
Reapplying the argument over $\sigma F$ shows that every output different from $R$ under this hypothesis leaves every root of $P$ as a simple pole at every embedding.
These are all finite nontorsion poles, and monicity gives their sum (11) exactly.

The relation $(1-t)R=B_2-tB_1$ forces $G\mid R$.
Coprimality with $P$ then gives $G\mid C$, including multiplicities.
All roots of $G$ are torsion, so the monic $G$ is integral and $G(0)$ is a unit with all conjugates of modulus one.
The divisor $G/G(0)$ has constant one, unit leading coefficient and measure zero at each embedding.
Division preserves integrality by polynomial division and preserves all three measures by additivity.
The reduced outputs are coprime by definition of $G$, and the three nonzero scalars in the relation give pairwise coprimality including the reduced input.
This proves the interval $[\mu,3\mu]$ for the sum at each embedding.

### Powers and the relative field

For $x^q=\eta a^p$ extend the embedding carrying $a$ to an outermost root to include $F,x,\eta$.
The image of $x$ has modulus $\rho^{p/q}$ since the image of $\eta$ is torsion.
Thus $p\le q$ and equality requires a pure output.
For $p=q$, the root $\varepsilon x$ of $R$ is nontorsion and its quotient by $a$ is torsion.
A power killing that quotient identifies two conjugates, which forces $\varepsilon x=a$ when every positive power preserves degree.
The inequality $p<q$ for $B\ne R(\pm X)$ holds for any number field without requiring integral outputs.

C933 v35 uses minima through degree $d$ including competitors of degree $d$ and strict decrease from $d-1$.
Finiteness at fixed degree forces $d\to\infty$ as $\mu\to0^+$.
Its record descent gives the required reciprocal irreducible units eventually.
If $\mathbb Q(a^n)$ were a proper subfield of $\mathbb Q(a)$, the relative norm of $a$ would have lower degree and positive total measure at most $\mu$ because all extensions of a fixed embedding agree in modulus on $a$.

For integral outputs after normalized division, take $K=FE$ in C995 v1 with a fixed bound $[K:E]\le D$.
The coefficient field of definition can be $F$, and constant one makes the inverse roots integral.
Averaging over embeddings after adjoining all roots counts each extension equally and gives the sum of absolute heights with multiplicities, retaining the leading coefficient.
Each full $K$-orbit contributes $\lambda_K(x)$ per copy, so $\lambda_K(x)\le\overline m\le\mu$ for each reduced output containing $x$.
For a mixed radical the lower bound on its orbit cost times $\mu$ in C995 v1 (1)–(2) tends to infinity for fixed $D$, contradicting the upper bound $\mu^2$.
The remaining nontorsion radicals have a positive reduced exponent after inversion if needed, and division introduced no roots.

Since $\eta\in K$ and $\mathbb Q(a^p)=\mathbb Q(a)$, one has $K(a)\subseteq K(x)$.
For coprime $p,q$, C995 v1 (6) gives $q/\gcd(q,t_a)$ lifts over each of the $e_a$ conjugates.
Their common absolute height is $p\mu/(qd)$, giving exactly $e_a\mu p/(d\gcd(q,t_a))$ per orbit copy in the mean.
At an individual embedding the inverse logarithms in (15) of that input depend on the transported orbit.
The supported alternating group still acts over $K$ for large $d$ at fixed $D$, so the orbit meets every inverse pair of its block and $e_a\ge b_0$.
These conclusions leave roots outside the indicated radical class unclassified.

### Occupied indices and disjoint subsets

For the coefficient conclusions the input may be any monic reciprocal integer polynomial of the stated even degree.
Without an occupied interior index every output would equal $R$.
Equality in modulus for an interior subset mean forces all products to agree.
The common $l-1$ positions can avoid any prescribed pair since $l\le N-1$, so exchanging the pair forces all factors equal.
Reality of the linear coefficient leaves only $K_\pm$.
At an occupied interior index a zero deficit forces both deficits to vanish by (4).
Both kernels would have to be $K_-$ to differ from $R$, violating distinctness at that embedding.
Thus both deficits are positive, $u=\sigma(t)>0$ differs from one, and $K_-$ requires only odd occupied interior indices.
Equation (12) gives $\sigma(a_l)=r_l(u-1)d_l$, so the sign in (5) is positive even if $u-1$ changes sign across embeddings.

The uniform ordered disjoint pairs have uniform marginals, and reverse conditioning is the adjoint for the probability inner products.
On mean-zero functions we may interchange the two spaces and take $k\le j$.
Counting the available slots gives $(k)_l/(N-j)_l$ times the indicator that $I$ misses $J$.
Inclusion-exclusion leaves just $(-1)^l f_I^{(j)}$ at the top level of that indicator modulo the lower span.
The reverse map gives the other factor with the same sign, so $T^*T$ acts by $\theta_l$ on the quotient.
Both successive spans are invariant and self-adjointness preserves the orthogonal complement of the smaller one.
The difference from $\theta_l$ times the identity therefore sends their orthogonal difference into the smaller span and its orthogonal complement, hence to zero.
This argument needs no linear independence of the indicator family, even when $j>N/2$.

The point indicators exhaust the domain filtration at level $k$.
Each ratio of consecutive positive-level scalars is less than one by $j<N-k$ and $k<N-j$.
The centered singleton indicator has variance $(k/N)(1-k/N)>0$, so the norm is exactly $\sqrt{\theta_1}$, also when $k=1$.
The union is uniform since every union has the same number of ordered splittings.
Multiplication of the two monomials gives the monomial of the union without conjugation.
After conditioning, Cauchy–Schwarz bounds the absolute value of the bilinear expectation by the product of the two norms with $T$ on the second centered function.
Unimodularity and reality of the means give squared norms $1-\lambda_l^2$ before conditioning, proving (14).

At the three occupied indices the same $u$ scales all deficits, and subtraction cancels their linear terms to give $E_2-uE_1=u(1-u)d_jd_k$.
The triangle inequality bounds the absolute difference by $|E_2|+u|E_1|$.
Using (14) twice and dividing by $u\sqrt{d_jd_k}$ gives the first line of (15).
Cauchy–Schwarz on the two square roots at each index gives factors $4-(1+u)d_l$ in $[0,4)$ since both deficits are positive and at most two.
Squaring and multiplying by $|r_jr_k|$ yields the strict factor $16$ in (5).
For $j=k$ the strict inequality $(1+u)d_j>D_j$ gives $(N-j)D_j<j(4-D_j)$, hence $ND_j<4j$.
The cancellation requires occupancy at $j+k$ and the stated range excludes $j+k=N$.

For integral outputs the absolute values of the nonzero integer norms of $A_{jk}$ and $a_j$ give $U_{jk}>1$ and, on the diagonal, $|r_j|>N/(4j)$.
All conjugates occur among the embeddings of $F$.
The strict estimates put $A_{jk}-2$ in $(-2,2)$ at each embedding for $U_{jk}\le4$, and likewise $a_j$ for $|r_j|\le N/(2j)$ on the diagonal.
For either such algebraic integer $y$, each root of $Z^2-yZ+1$ is integral and every conjugate has modulus one.
Kronecker applies to its irreducible nonzero minimal polynomial, giving the asserted traces.
For order $m$ the primitive conjugate gives $2+2\cos(2\pi/m)$ for $A_{jk}$, which tends to four and bounds $m$ under the fixed margin.

### Cyclotomic comparison and denominators

For $w=\zeta^{\pm i}$ the even geometric sum multiplied by $1+w$ equals $\sum_{a=0}^p w^a=1$.
Both factors in $s_i=(1+\zeta^i)(1+\zeta^{-i})$ are units and the product and its inverse lie in the real subfield.
Each embedded squared modulus lies strictly between zero and four.
Coincidence would give $\zeta^2=\zeta^{\pm1}$, excluded for $p\ge5$.
The binomial ratio gives $l(N-l)/H_N$ and both end corrections vanish.
If $L=0$, then $R=1+X^N$ contradicts $\mu>0$.
Thus the three entries are distinct with $t=s_2/s_1$ and $FE=E$.
Every embedded quadratic has trace strictly between $-2$ and $2$ and gives a nonpure kernel even in degree two.
The extremal embedding argument excludes every root of $P$ for each output without power degree preservation.
This argument applies to the rational parameter $1$ as well.

For $c\in\mathcal O_F$, subtracting $cR$ and using either unit gives precisely the condition $cL/H_N\in\mathcal O_F[X]$.
Integer linear combinations of the coefficients give the equivalent condition $cg/H_N\in\mathcal O_F$.
Writing $g/H_N=g'/Q$ in lowest terms, a Bézout identity for $g',Q$ gives $c/Q\in\mathcal O_F$ and multiplication gives the converse.
This proves the same ideal for either output, both together and the rational member, including ramified primes.
Taking the least common multiple of the reduced integer denominators gives (6), with the end coefficients contributing one.
Here again $G\mid C$, and division or multiplication by $G/G(0)$ preserves the test on each cleared polynomial since the leading coefficient is a unit.

For the rational member, (2) costs at most $\mu+1$ since only one parameter is nonzero.
The integer rows $QB(1),R$ give a nonconstant quotient because $B(1)$ and $R$ have constant one and are distinct.
Common cyclotomic factors do not affect the pole orders, and the complete primitive polynomial of simple nontorsion poles is $P$.
C147 v304 (2) applies with denominator measure $\mu\le1$ and either determinant-one matrix.
The identity gives $H\le\mu+1+\log Q$, hence $\mu\gg Q^{-24}$ or $Q\gg\mu^{-1/24}$.
Scaling the first row by $Q^{-1/2}$ and the second by $Q^{1/2}$ gives $H=h(R,B(1))+\tfrac12\log Q$, hence $\mu\gg Q^{-12}$.
For (7), C999 v2 (4) applies to exactly this $P,C,N,L$ with arbitrary padding degree and multiplicity.
Since $1/Q=\gcd(H_N,g)/H_N\le g/H_N$, inversion of that bound gives the extra factor $(\log(1/\mu))^{1/4}$ with an absolute constant.
In particular $Q>1$ eventually, independently of the prime and the coefficient field.
The joint integral lower bound obtained this way concerns the rational comparison alone.

### Source evidence and scope

I checked the six cited decisions and the corresponding independent findings at the bindings below.
For each of those Claims I verified that the prefix ending with the mathematical body has the SHA-256 recorded in the corresponding review.
I used this coverage for the stated input results and checked their application here without repeating the full earlier proofs.

The retained reading of Pri08, printed pages 255–256, (1.1) and Theorem 1.1 (1.2), permits complex polynomials of degree at most the index, with the coefficient normalization in L461.
I accepted that statement and checked the local argument in C999 v2 for the nonzero constant terms needed here.
Hay59, TIFR electronic edition, Part I §1.2, printed pages 1–4, gives the centered formula (1.2) with integrable boundary zeros.
Smy08, arXiv math/0701397v2, printed pages 322–327, supplies the measure and height conventions and the irreducible Kronecker case on page 322.
I used the cited local source inspections without a new audit of the original proofs.
I found no unsupported external premise in these uses.

Two comparisons with familiar results have a narrower source scope.
The open disk calculation gives the nonvanishing conclusion associated with the Grace–Walsh–Szegő coincidence principle.
Replacing $J$ by its complement in (13) gives the mean-zero norm for normalized subset inclusion, with the disjointness operator on the Kneser graph when $j=k$.
The cited passages provide no separate bibliographic locators for these comparisons.
Verifying those attributions would require a source check beyond the assigned inputs.
The candidate derives the first conclusion from (8) and the second from the indicator calculation, so neither comparison is a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v8 scope](../../claims/Yin_C_G0999_v8.md#origin) | I checked the role of the proposed pencil and the convention for real reciprocal kernels. |
| [Finding](#finding) | [C999 v8 statement](../../claims/Yin_C_G0999_v8.md#statement) | I checked all hypotheses, the distinctness requirements, both field ranges and (1)–(7). |
| [Finding](#finding) | [C999 v8 open disk](../../claims/Yin_C_G0999_v8.md#proof) | I checked the normalizations in (8)–(9), scaling and nonvanishing with missing degrees. |
| [Finding](#finding) | [C999 v8 specialization](../../claims/Yin_C_G0999_v8.md#boundary) | I checked (10), exact degree, the circle argument and the only possible first pure power for degree at least three. |
| [Finding](#finding) | [C999 v8 extremal directions](../../claims/Yin_C_G0999_v8.md#radius) | I checked tied moduli, order of specialization, the last quadratic, reciprocity and the two equality cases. |
| [Finding](#finding) | [C999 v8 joint integral](../../claims/Yin_C_G0999_v8.md#angles) | I checked pairing, phase integration, the exact quadratic integral and averaging at all embeddings. |
| [Finding](#finding) | [C999 v8 shared roots](../../claims/Yin_C_G0999_v8.md#survival) | I checked (3), the pole identity (11) and normalized division with all multiplicities. |
| [Finding](#finding) | [C999 v8 powers and orbits](../../claims/Yin_C_G0999_v8.md#powers) | I checked the rational exponent bound, the equality case and the bounded relative degree application. |
| [Finding](#finding) | [C999 v8 deficits](../../claims/Yin_C_G0999_v8.md#signs) | I checked pure powers, signs, occupied indices and (12) under arbitrary embeddings. |
| [Finding](#finding) | [C999 v8 disjoint subsets](../../claims/Yin_C_G0999_v8.md#operator) | I checked the adjoint, filtration, extremizing level and the bilinear covariance in (13)–(14). |
| [Finding](#finding) | [C999 v8 coefficient bounds](../../claims/Yin_C_G0999_v8.md#bounds) | I checked the cancellation and both strict estimates from (15), including repeated subset sizes. |
| [Finding](#finding) | [C999 v8 norms and traces](../../claims/Yin_C_G0999_v8.md#norms) | I checked both norm thresholds, the quadratic lift and the order bound at fixed margin. |
| [Finding](#finding) | [C999 v8 cyclotomic units](../../claims/Yin_C_G0999_v8.md#units) | I checked the inverses, distinctness, quadratic kernels, line parameter and coprimality at every embedding. |
| [Finding](#finding) | [C999 v8 clearing ideal](../../claims/Yin_C_G0999_v8.md#denominator) | I checked (6) before and after common division, both pole estimates and the uniform logarithmic gain in (7). |
| [Finding](#finding) | [C999 v8 limits](../../claims/Yin_C_G0999_v8.md#limits) | I checked which restrictions survive and where the existence question remains open. |
| [Finding](#finding) | [C917 v193 operator convention](../../claims/Yin_C_G0917_v193.md#operators) | I checked (2) for the unsigned normalization, even degree and repeated kernel roots. |
| [Finding](#finding) | [C917 v193 measure comparison](../../claims/Yin_C_G0917_v193.md#transfer) | I checked the logarithmic comparison for monic reciprocal inputs and measure-zero kernels. |
| [Finding](#finding) | [C917 v193 decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | I checked the selection of the operator and transfer arguments. |
| [Finding](#finding) | [R1897 finding](Yin_R_G1897_v1.md#finding) | I verified independent coverage of the convolution convention and measure transfer. |
| [Finding](#finding) | [C999 v1 paired factors](../../claims/Yin_C_G0999_v1.md#statement) | I checked the factorization with both endpoint multiplicities. |
| [Finding](#finding) | [C999 v1 decision](../../claims/Yin_C_G0999_v1.md#decision-initial-coefficients) | I checked selection of the statement containing the factorization. |
| [Finding](#finding) | [R2850 finding](Yin_R_G2850_v1.md#finding) | I verified the scope of the independent check of the kernel definitions. |
| [Finding](#finding) | [C999 v2 content estimate](../../claims/Yin_C_G0999_v2.md#statement) | I matched the input, padding and absolute constants in (4). |
| [Finding](#finding) | [C999 v2 composition and phases](../../claims/Yin_C_G0999_v2.md#composition) | I checked the direct constant-term proof and phase averaging in (10) and (5). |
| [Finding](#finding) | [C999 v2 subset equality](../../claims/Yin_C_G0999_v2.md#endpoint) | I checked the equality test for a strict interior coefficient. |
| [Finding](#finding) | [C999 v2 quadratic change](../../claims/Yin_C_G0999_v2.md#content) | I checked the coefficient ratio and the use of the primitive direction in (4). |
| [Finding](#finding) | [C999 v2 decision](../../claims/Yin_C_G0999_v2.md#decision-width-and-separation) | I checked selection of the content bound, composition proof and equality test. |
| [Finding](#finding) | [R2851 finding](Yin_R_G2851_v1.md#finding) | I verified the independent coverage of (4), its primitive normalization and the two multiplier arguments. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the all-degree minimum in (9), eventual reciprocity and the degree descent for every power. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record reduction. |
| [Finding](#finding) | [R1890 finding](Yin_R_G1890_v1.md#finding) | I verified the independent coverage of strict decreases, reciprocity and the norm descent. |
| [Finding](#finding) | [C995 v1 relative estimates](../../claims/Yin_C_G0995_v1.md#statement) | I checked the base field quantifier and the mixed radical exclusion from (1)–(2). |
| [Finding](#finding) | [C995 v1 integral polynomial](../../claims/Yin_C_G0995_v1.md#polynomial) | I checked applicability after common division with the first coefficient one. |
| [Finding](#finding) | [C995 v1 individual lines](../../claims/Yin_C_G0995_v1.md#scale) | I checked the exponent convention, maximum root order and fiber degree in (6). |
| [Finding](#finding) | [C995 v1 embedding costs](../../claims/Yin_C_G0995_v1.md#cost) | I checked (14)–(15) with extension counts, multiplicities and the mean orbit cost. |
| [Finding](#finding) | [C995 v1 block action](../../claims/Yin_C_G0995_v1.md#actions) | I checked transitivity on pairs in one block after bounded relative extension. |
| [Finding](#finding) | [C995 v1 decision](../../claims/Yin_C_G0995_v1.md#decision-relative-orbits) | I checked selection of the relative estimates and the orbit formulas. |
| [Finding](#finding) | [R2840 finding](Yin_R_G2840_v1.md#finding) | I verified independent coverage of the field changes, individual lines and embedding averages. |
| [Finding](#finding) | [C147 v304 pole models](../../claims/Yin_C_G0147_v304.md#models) | I checked (2) for the full simple pole class, denominator measure and both row changes. |
| [Finding](#finding) | [C147 v304 decision](../../claims/Yin_C_G0147_v304.md#decision-bounded-pole-models) | I checked the selected uniform estimate at bounded denominator measure. |
| [Finding](#finding) | [R2547 finding](Yin_R_G2547_v1.md#finding) | I verified independent coverage of (1)–(2) for unreduced integer presentations and complex determinant-one matrices. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision and its contract selection solely as context. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the unrestricted alternatives to the limits of these tests. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md#composition) | I checked the recorded reading of printed pages 255–256 for degrees at most the index and complex coefficients. |
| [Finding](#finding) | [L461 multiplier](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | I checked the unsigned coefficient normalization and the multiplicative measure inequality. |
| [Finding](#finding) | [L461 source scope](../../ledger/Yin_L_G0461_v1.md) | I checked “Sources and scope” at lines 14–21 for the edition, theorem locator and proof inspection limit. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR centered formula (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, absolute height convention and page 322 irreducible Kronecker case. |
