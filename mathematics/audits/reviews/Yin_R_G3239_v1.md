---
author: Yin
---

# Common denominators for polynomial rules preserving the closed disk

## Finding

At 2027-01-01T09:05 UTC I found no mathematical gap in the entire working [C904 v347](../../claims/Yin_C_G0904_v347.md#statement), including (1)–(15), the examples and the final two constructions.
I checked all 443 lines, covering 27,685 bytes with SHA-256 `FC706AA3D142F9C5CABE6411347A63ED4B595A60E4EE8950B2DDA9627FB768DC`.
The classification holds for $1\le h\le 2g$ with one integral specialization and $1\le D\le 10^{-6}g$, without any degree bound on the coefficient polynomials.
The total measure bound (2) holds for every complex specialization under the disk hypothesis alone with the indicated degree bound $b$.
The order of the denominator obstruction is sharp for nonconstancy.
The proof leaves open how to force a positive measure integral factor on a hypothetical sequence of shrinking records.

Sheng Yin is the human author of this record.
I was the delegated Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed file and hash, the objective, the requested checks and the scope of the delegation.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld, including the norm argument in C933 v35.
I then checked the applicable input decisions, review passages, retained source evidence and the norm calculation filed after the assessment in C231 v1.
I used no development dialogue or author defense.
This independent review covers the intermediate proof and makes no Claim adoption or Task decision.

### Reference and support

Each trace has a nonzero inverse pair, with a double root allowed at trace $\pm2$.
Independent unit phases realize the full interval in each trace coordinate.
For $c^\alpha$ the lexicographically leading vector has entries $\sum_{i\ge t}\alpha_i$ at positions $t$ and coefficient $(-1)^{\sum i\alpha_i}$.
Successive differences recover $\alpha$, so the greatest leading vector survives over any prime field as well as over the rationals.
Conversely the largest monomial of a symmetric polynomial in the traces has weakly decreasing exponents.
Subtracting the corresponding signed product of elementary symmetric polynomials preserves the separate degree bound and terminates in a finite set of monomials.
This justifies the integral elimination used for the second reference and the examples.

The reverse of each monic polynomial has constant term one even when some roots vanish.
The integral inverse of $A_0$ in the formal series ring gives $D B_q$ integral at every order, including $q>h$.
Expansion of the linear factors gives the minus sign and the factor $q$ in (3).
At the first difference $j$, the coefficient of $\log B$ equals $B_j=[z^j](A-A_0)$.
In the first comparison the constant reference can have roots outside the disk.
Its nonzero frequencies vanish, so (4) uses only $p_q(H)$ with norm at most $h$ there.
The second comparison uses two disk bounds and hence has norm at most $2h\le4g$.

In the induction for (5), the nonlinear terms at order $q$ have support size at most $\sum_i\lfloor q_i/j\rfloor\le\lfloor q/j\rfloor$.
A violating mode survives in $W_q$, and every mode of its largest support size $s$ then has modulus at least $q/D$, since only the linear term contributes there.
The vanishing below $j$ gives $s\ge2$ in any such failure.
Independent signs and placements give at least $2^s\binom gs$ distinct modes even with repeated magnitudes.
Integrating the squared modulus therefore bounds this count by $16g^2D^2$.
For $5\le s\le g$ the successive ratios decrease, so the smaller endpoint gives a lower bound.
Both $32(g/5)^5$ and $2^g$ exceed $16g^4$ for $g\ge10^6$, since $2^g/g^5$ exceeds one at $32$ and increases thereafter.

For (6) the same vector of independent signs is used in each coordinate of the product measure.
The density lies in $[0,2]$ and integrates to one.
The sign prefactor requires an odd count for every label, and a chosen cosine requires a nonzero exponent in that coordinate.
Maximal support $s$ forces one use of each label, giving $(g)_s$ injections even when two labels have the same frequency.
For each injection the $2^s$ equal coefficients cancel the cosine weights $2^{-s}$.
The signed average is exactly $(g)_s w/s^s$, with modulus at most the supremum norm.
For $2\le s\le4$ each factor of $(g)_s$ is at least $g/2$, so $(g)_s/s^s\ge g^2/64>4gD$.
This excludes every violation and gives the same support bound for $\log B$ and $W_q$, including their possible constant terms.

### Coefficients of maximal support and the integral shift

For the monomial on the first $r$ coordinates in (7), write $S_i$ for the supports from a product of positive orders $q_i$ in the formal exponential.
The required inequalities are
$$
r\le\left|\bigcup_i S_i\right|\le\sum_i |S_i|
   \le\sum_i\lfloor q_i/j\rfloor\le\sum_i q_i/j=r.
$$
Thus the supports partition precisely those coordinates, every $q_i=j|S_i|$, and each occupied exponent equals the prescribed $a$.
This excludes constant factors of positive order, cancellation and extra coordinates.
A partition with $m$ blocks has $m!$ orderings even when block sizes coincide, cancelling the exponential denominator.
For ordered sizes $s_i$ the number of placements is $r!/\prod_i s_i!$, giving the exponential generating function as written through $r=g$.
For $r\le g/2$ a nonzero $L_r$ produces a maximal mode of coefficient $-rjL_r$ in $W_{rj}$.
Equation (6), $(g)_r\ge(g/2)^r$ and $4r^r/r!\le4^r$ give (8).
The last comparison starts at equality for $r=1$ and the successive ratio on the left is $(1+1/r)^r<4$.

The shift by $\exp(-kt)$ uses integral binomial weights, so $DN_r$ stays integral through order $g$, and only the linear term of the logarithm changes.
For $D=1$ the linear coefficient is already integral.
Otherwise a nonzero residue $\beta$ satisfies $1/D\le|\beta|\le1/2$ for either choice in a tie.
Minimality gives $2\le n\le\lfloor\log_2(2D)\rfloor+1$ and $R=2+\lfloor\log D\rfloor\ge2$.
Both orders are bounded by $3+\log_2 g$, whose ratio to $g$ decreases and is below $1/8$ at $10^6$.
This covers (8) and every successive ratio used below.

For $n\ge3$, the inequality $D|\beta|^{n-1}\ge1/2$ includes equality, in particular $D=2$ and $|\beta|=1/2$ at $n=3$.
With $\delta=10^{-6}$ this gives $n^2/(g|\beta|^2)\le2\delta n^2 2^{3-n}\le18\delta$, since successive ratios of $n^2 2^{3-n}$ are at most $8/9$.
After factoring out the singleton weights, each remaining partition specifies a nonempty collection of distinct larger subsets.
Allowing all such collections only increases the sum of absolute weights and gives the product estimate in (10).
The contribution in its exponent from size $r$ is at most $gx^r/r$ for $x=8n/(g|\beta|)$.
Now $gx^2\le1152\delta$, so $x<1/2$ and the exponent is at most $gx^2$.
The relative error is at most $\exp(0.001152)-1<1/2$, forcing $0<D|N_n|<3/4$.

For $n=2$ the strict inequality $D|\beta|^2<1/2$ holds.
Once $N_2,\ldots,N_{r-1}$ vanish, the order $r$ correction to $\log(1+\beta t)$ is exactly $N_rt^r/r!$, giving the sign in (11).
The upper bound on $D|L_r|$ starts at $64D/g$ and decreases by the ratio $8r/g$.
Every factor $i|\beta|$ for $2\le i<r\le R$ is at most $(1+\log D)/\sqrt{2D}$, whose maximum for $D\ge1$ is $\sqrt{2/e}$ at $D=e$.
The empty product at $r=2$ gives the same strict bound $D(r-1)!|\beta|^r<1/2$.
Thus $D|N_r|<64\delta+1/2<1$ and induction gives zero through $R$.
Cancelling $(R-1)!$ at the last order gives $1\le(D|\beta|)^R\le8D(8D/g)^{R-1}<8(8e\delta)^{R-1}<1$ since $D<e^{R-1}$ and $R\ge2$.
This proves integrality at every positive frequency.
Finite support and inversion symmetry now give (12), with a possibly rational constant and integral Chebyshev coefficients.

### Equality in the two comparisons

In (13) the alternating average at the $2\ell$ roots of unity selects just the two extreme Laurent terms, giving $2b_\ell$ even for $\ell=1$.
Centering changes neither term.
The real summands have modulus at most half the oscillation, so equality at oscillation four forces $b_\ell=\pm1$ and every summand to equal $2b_\ell$.
The $\ell+1$ distinct trace values then determine the centered polynomial as $b_\ell C_\ell$.

A varying rule has a nonzero first difference from $H_{c_*}$ that vanishes at $c_*$.
Hence $f$ is nonconstant, including when $c_*$ lies outside $K_g$.
Taking all traces at a maximizer of $f$ and then all at a minimizer gives the full oscillation $gj\operatorname{osc}f$ of the real power sum, whose absolute value is at most $h$.
Thus $4gj\le gj\operatorname{osc}f\le2h\le4g$ forces $j=1$, $h=2g$ and oscillation four.
The full range $[-2g,2g]$ centers $p_1(H)$ at zero and the sign in (1) is $-b_\ell$ from this comparison.
The resulting identity holds in the coefficient ring by (12) and the polynomial identity for the centered $f$.

The signed powers have quadratic factors $X^2-\epsilon C_\ell(y_i)X+1$, giving an integral polynomial reference with the same first power sum.
At all traces equal to two, equality in the real part bound forces every root of $H$ to equal $\epsilon$, so both lists agree there.
Any new first difference has $j\ge2$ and again gives a nonconstant $f$.
The bound $4gj\le8g$ forces $j=2$, oscillation four and the full centered range $[-4g,4g]$ for the difference of the power sums.
Since $C_{\deg f}(2)=2$, its absolute value at that same tuple would be $4g$, contradicting agreement.
The signed powers multiply each positive log modulus by $\ell$ with multiplicities preserved, and a constant rule has measure zero by the disk hypothesis.

### Total measure and strict records

Each coefficient of $S_c$ is separately affine in the traces, so multiplication by $\prod_i u_i^b$ clears every negative exponent in the whole family in (2).
For the resulting polynomial $G$, the regularized circle mean of $\tfrac12\log(|G|^2+\varepsilon^2)$ is subharmonic in each parameter.
At a fixed circle point the integrand has Laplacian $2\varepsilon^2|\partial G|^2/(|G|^2+\varepsilon^2)^2\ge0$.
On compact parameter disks a common upper bound for $0<\varepsilon\le1$ permits decreasing passage to the logarithmic mean in the submean inequality.
The limit is upper semicontinuous and includes degree loss and value $-\infty$ at the zero polynomial.
Iteration of the disk maximum principle therefore gives an upper bound of zero from the unit torus.
Restoring the scalar gives (2) since $m(P_c)=-\sum_i\log|u_i|$ for the chosen nonzero inner representatives.
This includes $b=0$, repeated pairs and unit moduli.

For (9) of C933 v35 the polynomial $2$ gives the ceiling $\log 2$, which bounds the absolute value of the coefficient at degree $d-i$ by $2\binom di$ for competitors of degree $d$ within that ceiling.
Finiteness at each bounded degree gives attainment and, under failure of the gap, infinitely many strict drops tending to zero.
At a strict drop below $\log 2$, the leading coefficient of a minimizer has modulus one.
A zero root could be removed in contradiction to strictness, and the absolute value of the nonzero integral constant term is less than two.
Additivity and nonnegativity on integer factors force irreducibility.
Smyth's strict threshold gives reciprocity on the tail, and inversion has no fixed root there.
Pairing gives even degree and an integral trace polynomial, since the centered reciprocal Laurent polynomial is an integral sum of a constant and the pairs $X^i+X^{-i}=C_i(X+X^{-1})$.

For a root $\alpha$, set $K=\mathbb Q(\alpha)$, $L=\mathbb Q(\alpha^n)$ and $\gamma=\mathrm N_{K/L}\alpha$.
Above each embedding of $L$, the $[K:L]$ conjugate values of $\alpha$ have the same modulus, so their $\log^+$ contributions sum to the $\log^+$ of the absolute value of the corresponding norm image.
Counting the restrictions to $\mathbb Q(\gamma)$ gives $\mu=[L:\mathbb Q(\gamma)]m(\gamma)$ for the minimal polynomial measure of the unit $\gamma$.
A proper subfield $L$ would yield a smaller degree with positive measure at most $\mu$, even when the measure is unchanged.
Every signed power thus retains degree $2g$ and its monic rational output in (1) is its minimal polynomial.

For $h<2g$ each counted integral factor costs strictly more than $\mu$, including repeated copies, and the monic rational complement costs at least zero.
This proves (14) for $r\ge1$ and excludes any such factor for $b\le1$.
The proposed condition $r\ge b\ge1$ on a subsequence would contradict (14) if available on every shrinking sequence.
For integer-valued coefficients the iterated forward differences at zero give integral binomial basis coefficients, and $\prod_i\alpha_i!$ divides $b!$ for $|\alpha|\le b$, including $b=0$.
For a rational specialization any common divisor greater than one after least clearing would divide the leading coefficient $d_0$ and reduce the denominator.
Thus the primitive polynomial pays the additional $\log d_0$, at least $\log2$ when $d_0>1$.

### Examples and limits

In (15) the recurrence for $C_p$ and reduction of $(u+u^{-1})^p$ modulo $p$ give $C_p(Y)\equiv Y^p$ by injectivity.
The numerator reduces to $(-c_1)^p-(-c_1)$, a nonzero polynomial vanishing at every vector over the prime field.
This gives both the exact denominator $p=2g+1$ and integer values, and $4g/p<2$ puts the output roots on the circle.
For both controls $g\ge2$ divides neither $1$ nor $2g+1$, so invariance under multiplication by $g$th roots of unity kills both power sums and the output is $X^2+1$.
The first input has measure zero and the second has $g$ exterior roots each contributing $\log((3+\sqrt5)/2)/g$.
An integral output of positive measure requires $|U|\ge3$, giving the stated fixed lower bound.
For the normalized derivative, repeated roots and the intervals between distinct roots account for all $g-1$ derivative roots in the segment.
At $Y^g$ the lift is integral, and at $Y^g+Y^{g-1}$ the next coefficient of the lift is $(g-1)/g$.
The derivative has one root $-(g-1)/g$ and $g-2$ zero roots, covering $g=2$ as well.
Hence the monic measure is zero and the primitive measure is $\log g$.

In the prescribed target construction each coefficient of the powered product has separate trace degrees at most $n$, hence ordinary degree at most $n$ in $c$.
The negative of the first power sum has separate degree $n$, so its ordinary degree is at least $n$ by separate affinity of the $c_i$.
Its leading square survives in the real sum of squares and $\deg A_n=2n$.
Reflecting exterior roots through the circle preserves the boundary modulus after multiplying by their absolute values.
The new leading coefficient is $e^{n\mu}$, so orthogonality gives $A_n(c_*)\ge e^{2n\mu}$ at the real integral input.
On $K_g$ the two endpoint coefficients give the lower bound two and squared binomial bounds sum to $\binom{4g}{2g}$.
For fixed $g,c_*,T$ with $\mu>0$, the perturbation thus tends uniformly to zero at all $k+1$ nodes.
Monicity survives since $T-C_k$ has lower degree, and opposite endpoint signs give $k$ distinct interior roots, also for $k=1$.
At $c_*$ the multiplier is one.
In the $g=2$ example odd powers permute the primitive eighth roots, so $A_n=2$ there and $0<6/A_n(c_*)<1$ for sufficiently large odd $n$.

The threshold statements of C1010 v2 and v6 and the supremum in v9 agree with the comparisons in the candidate.
For v9 the condition concerns pairwise distinct entries $z_i^{\pm n}$ for every positive integer $n$ on tuples of algebraic units, with $g\ge4$ and the integrality test specified there.
The prescribed target already enters the construction.
For the affine test, expanding each linear factor gives the displayed weights, which sum to one even for complex traces.
On the interval the independent parameters lie in $[0,1]$ and give precisely the mixtures required by this test, including the endpoints.
For $g\ge2$ the lift has degree $2g-2$ and affine coefficients.
At $g=1$ the monic degree zero trace output is constant, and $D\le10^{-6}g$ is impossible for every $g<10^6$.
The proposed range $D\le Cg$ with $C>10^{-6}$ supplies no argument forcing a positive integral factor.

### Source evidence

I found the local source evidence sufficient for the uses reviewed.
I accept complex factorization with multiplicities from the recorded statement of Sha23, May 2023, Theorem 6.33 and Corollary 6.34 on page 54.
I checked the Haar probability normalization in the audit of Den09, arXiv v1, §1, pages 1–2.
For the root sum I accept the centered Jensen formula in Hay59, TIFR electronic edition, Part I, §1.2, pages 3–4, (1.2), with the audited boundary treatment.
Removing the monomial at zero preserves the circle modulus and makes the center value nonzero.
The interior corrections cancel precisely the negative root logarithms in the center value, leaving $\log|a|$ and all exterior contributions, including the empty sum for a constant.
Boundary zeros are logarithmically integrable and contribute zero.
For the record reduction I accept Smy71, published page 169, using the retained inspection of pages 169–175 for the strict inequality $e^\mu<\theta_0$ and the monic irreducible unit with root different from zero and one.
The coefficient lemma's constant endpoint plays no role in that application.
I used the local inspections without rereading the original publications or reauditing their proofs.
I checked the cited comparison results at their stated interfaces and used no separation theorem to infer existence of an integral competitor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v347 statement](../../claims/Yin_C_G0904_v347.md#statement) | I checked the trace domain, multiplicities, disk hypothesis, one integral value, degree range and distinct hypotheses of (1) and (2). |
| [Finding](#finding) | [C904 v347 question](../../claims/Yin_C_G0904_v347.md#origin) | I checked the comparison with the earlier integral rules and the scope of the denominator question. |
| [Finding](#finding) | [C904 v347 power sums](../../claims/Yin_C_G0904_v347.md#reference) | I checked both integral references, the formal inverse, the first difference and the nonconstant modes in (3) and (4). |
| [Finding](#finding) | [C904 v347 support](../../claims/Yin_C_G0904_v347.md#support) | I checked the induction, the orbit endpoints, repeated frequencies and the exact signed average in (5) and (6). |
| [Finding](#finding) | [C904 v347 exponential formula](../../claims/Yin_C_G0904_v347.md#series) | I checked disjointness, labeled partitions, truncation through order $g$ and the maximal support estimate in (7) and (8). |
| [Finding](#finding) | [C904 v347 integral shift](../../claims/Yin_C_G0904_v347.md#shift) | I checked both threshold cases, nearest integer ties, all constants and the recovery of (12) from (9)–(11). |
| [Finding](#finding) | [C904 v347 equality](../../claims/Yin_C_G0904_v347.md#equality) | I checked (13), both oscillation arguments, the common endpoint and the signed power identity over complex inputs. |
| [Finding](#finding) | [C904 v347 record tests](../../claims/Yin_C_G0904_v347.md#records) | I checked (2), strict minima, the degree of powers, (14), factorial clearing and the leading coefficient cost. |
| [Finding](#finding) | [C904 v347 linear denominators](../../claims/Yin_C_G0904_v347.md#examples) | I checked (15), the zero and positive measure controls, the quadratic threshold and the derivative specializations. |
| [Finding](#finding) | [C904 v347 limits](../../claims/Yin_C_G0904_v347.md#limits) | I checked the separation comparisons, uniform prescription for a fixed target, the odd exponent example and the affine mixtures. |
| [Finding](#finding) | [C1010 v2 coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the inverse pairs, the threshold quantifier in (2) and the precise real domain of (6). |
| [Finding](#finding) | [C1010 v2 leading vectors](../../claims/Yin_C_G1010_v2.md#roots) | I checked the leading coefficient over every prime field and integral symmetric elimination with separate degree bounds. |
| [Finding](#finding) | [C1010 v2 orbit](../../claims/Yin_C_G1010_v2.md#orbit) | I checked the count from support placements and independent inversions. |
| [Finding](#finding) | [C1010 v2 powers](../../claims/Yin_C_G1010_v2.md#powers) | I checked the recurrence, multiplicities, degree and both norm bounds for the powered coefficients in (6). |
| [Finding](#finding) | [C1010 v2 differences](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the integral basis and factorial divisor in (9) for every degree bound. |
| [Finding](#finding) | [C1010 v3 orthogonality](../../claims/Yin_C_G1010_v3.md#coefficients) | I checked the squared norm and orbit count with probability measure on the product of circles. |
| [Finding](#finding) | [C1010 v3 signs](../../claims/Yin_C_G1010_v3.md#signs) | I checked the maximal support case of (7) with independent labels for equal frequencies. |
| [Finding](#finding) | [C934 v9 alternating average](../../claims/Yin_C_G0934_v9.md#classification) | I checked the extreme coefficient calculation after centering and the equality condition. |
| [Finding](#finding) | [C904 v28 disk maximum](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the regularized means and the maximum argument through zero and degree loss. |
| [Finding](#finding) | [C904 v28 derivatives](../../claims/Yin_C_G0904_v28.md#statement) | I checked the first normalized derivative and its monic lift for trace degree at least two. |
| [Finding](#finding) | [C933 v35 strict minima](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity on the shrinking tail and preservation of degree for every power. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding product and multiplicity in (17)–(19) as used in the strict record argument. |
| [Finding](#finding) | [C904 v30 integral rules](../../claims/Yin_C_G0904_v30.md#statement) | I checked the circle and integral coefficient hypotheses for the introductory comparison only. |
| [Finding](#finding) | [L501 v1 universal formulas](../../ledger/Yin_L_G0501_v1.md#universal) | I checked the context of the larger output degree range for individual factors. |
| [Finding](#finding) | [C1010 v6 threshold](../../claims/Yin_C_G1010_v6.md#statement) | I checked the comparison with the uniform nonvanishing conclusion in (2) for a prescribed positive threshold. |
| [Finding](#finding) | [C1010 v9 supremum](../../claims/Yin_C_G1010_v9.md#statement) | I checked the domain, test conditions and equality of (1) for distinct signed powers in dimension at least four. |
| [Finding](#finding) | [Sha23 complex zeros](../literature/Sha23/readme.md#polynomials) | I checked the May 2023 statements on page 54 for factorization with multiplicities. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv v1, §1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation including the leading scalar and removal of zero roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded signs, center hypothesis and boundary integrability for (1.2) on pages 3–4. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and inspection depth for the reciprocity input of C933 v35. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the scope of the recorded endpoint qualification in the coefficient lemma. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as context for the delegated review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total measure convention for the comparison with the intermediate result. |
| [Finding](#finding) | [R3034 v1](Yin_R_G3034_v1.md#finding) | I compared the prior coverage of C1010 v2 for leading vectors, powers, differences, orbits and the threshold. |
| [Finding](#finding) | [R3033 v1](Yin_R_G3033_v1.md#finding) | I compared the coverage of the repeated frequency and injection counts in C1010 v3. |
| [Finding](#finding) | [R1943 v1](Yin_R_G1943_v1.md#finding) | I checked the scope of the alternating average in C934 v9. |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the prior coverage of regularization, boundary maxima and differentiation in C904 v28. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the record reduction and strict degree descent covered in C933 v35. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review for the norm identity in C231 v1. |
| [Finding](#finding) | [R562 v1649](Yin_R_G0562_v1649.md#degree-and-equality) | I checked the earlier scope for the integral rules comparison in C904 v30. |
| [Finding](#finding) | [R3047 v1](Yin_R_G3047_v1.md#finding) | I checked the coverage of the threshold and cutoff in C1010 v6. |
| [Finding](#finding) | [R3048 v1](Yin_R_G3048_v1.md#finding) | I checked the simultaneous input quantifier for C1010 v6. |
| [Finding](#finding) | [R3077 v1](Yin_R_G3077_v1.md#finding) | I checked the prior coverage of the two domains in (1) of C1010 v9. |
| [Finding](#finding) | [R3078 v1](Yin_R_G3078_v1.md#finding) | I checked the distinction between the supremum and individual tests in C1010 v9. |
