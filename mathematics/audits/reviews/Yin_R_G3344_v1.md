---
author: Yin
---

# Individual pole coefficients and the cost of passing to a larger modulus

## Finding

At 2027-01-01T14:32 UTC I found **no mathematical gap** in (2), (3), the strict record consequence or the comparison (5)–(7) of [C1028 v19](../../claims/Yin_C_G1028_v19.md#statement).
I reviewed the entire working file at SHA-256 `6C7739057504971E462F3EE713EAE1280DC7AA4C55FBEBE5EF13BCB0A4176E97`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, questions and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories withheld, including the norm identity in C231 v1 and its derivation in C933 v35.
I then checked the selected input decisions, the original norm argument following the history in C231, the cited review findings and the local source evidence.
This intermediate review concerns the individual G0001 work under the common G0002 objective and gives no Task verdict.

The introductory comparison with C1028 v12 concerns the method and the common range of the two statements.
For instance, take $M=\lceil\exp(x^\delta)\rceil$ and the common integer numerator $a=M+1$.
These parameters satisfy the coprimality and first size alternative of v12 eventually.
The numerator height $h(a)\sim x^\delta$ exceeds the cap in v19.
Thus the two coefficient ranges differ.
The proof of (2) uses exactly the height cap and both modulus bounds in (1).

### Evaluation before and after taking powers

With $A=O[X]/(P)$ and $B=O^d$, evaluation has full rank over the fraction field, and diagonal elimination over $O$ gives $\operatorname{length}_O(B/A)=v(\Delta)$.
The constant coefficient of $P$ makes $X$ a unit in $A$, so the argument includes Laurent polynomials.
The induced map of quotients in (6) may have a kernel.
Its cokernel is a quotient of $B/A$ because the image in the target consists of the classes represented by $A$.
The target length is exactly $\sum_i\min(ka,kv(D(\gamma_i)))=k b_a(D)$, with contribution $ka$ at a zero.
In $R_{ka}$, multiplication by $D^j$ maps the quotient by $D$ onto $D^jR_{ka}/D^{j+1}R_{ka}$.
The $k$ successive lengths sum to $l_{ka}(D^k)$, which is at most $k l_{ka}(D)$.
Consequently the index costs $v(\Delta)/k$ in (5) even with content, ramification or a nonmaximal order.

For a check at a ramified prime over $2$, take $a=v(2)>1$, $P=X^2-1$ and $D=X-1$.
Then $v(\Delta)=a$, $b_a(D)=2a$ and $l_a(D)=a$.
In the basis $1,D$ the identity $D^2=-2D$ gives $l_{2a}(D^2)=3a$, so the cokernel allowance $a$ is attained in the first inequality of (6) for $k=2$.
Keeping $l_a(D)$ on the right of (5) with this $k$ would fail.

Under extension each valuation and each cutoff scale by the relative ramification index, including the truncated diagonal entries of multiplication with a zero entry treated at the cutoff.
The log norm scales by the relative residue degree, and the sum of these local degree products cancels the change in field degree.
A coefficient of minimum valuation stays minimal, so the same primitive representative works above the prime and at $M^k$.
The weighted sum of the cutoffs at $M$ is $u$.
Since $\Delta^2=\operatorname{disc}P$ is a nonzero integer, the weighted cost above $M$ is at most $\log|\operatorname{disc}P|/(2k)$.
The squared product of the Vandermonde row norms is at most $d^d\exp(2(d-1)\mu)$ in the application, as required in (8).

### Heights, short relations and the derivative

Probability arclength and the root formula retain the leading coefficient and all multiplicities.
The product formula counting both members of each complex pair and using integer ideal valuations gives $h(c^{-1})=h(c)$.
Multiplying nonzero reductions proves multiplicativity of the finite norm, and factoring out $G$ at every place gives the three nonnegative terms in the decomposition of $H$.
After a Laurent shift, $P$ divides $G$ at all its distinct roots, so $\mu\le H$ even for an unreduced presentation.
Every root is a nontorsion unit of height $\mu/d$, and Voutier gives $\mu^{-1}\ll x^3$.

Failure of the uniform estimate for fixed $\delta,A_0$ gives a sequence with $\tfrac18\log\log x-H\to+\infty$, hence $e^{8H}=o(\log x)$.
In C904 v309 the two analytic quotients supply a single averaged mass of total at most two.
For $\tau=c e^{-4H}$ the shifts of C147 v310 bound the exterior mass on any $2s_0$ retained indices by $C\tau s_0$, where $s_0$ is the shift count.
At full column rank the triangular scaling of the first independent rows gives a mean log determinant at least $-2s_0H$.
At least $s_0$ indices lie outside the shifts, giving the upper bound $-2s_0H+(s_0/2)\log(2Cc)$ by the row norms and concavity.
Choosing $2Cc<1$ forces a relation, and the column bound on its signed minors gives height at most $2s_0H$.
Counting the box gives (9) with $s=\max(2,s_0)$ and constants independent of the field.

The coefficient subvector of $V$ has height at most $2sH$, and every conjugate is divisible by the same rational $P$.
The pivot rows of their span are fixed by the Galois group, and the minors for rank $p\le s$ give primitive integral log length at most $\log s+\log(p!)+2psH<J_0$.
Across a gap $b$ of a minimal vanishing subsum the shifted suffix has nonzero integer norm and each conjugate is bounded by $e^{J_0}\max(1,|\gamma|)^{-b}$.
This gives $b\mu\le dJ_0$ and total span at most $dW_0$.
For the subsequent minimal rational dependence the evaluation columns have rank $t-1$ by passing through the power basis.
Their signed minors on independent rows are the primitive relation times a nonzero algebraic integer by Bézout's identity.
Averaging over the splitting field bounds the log length by $\log(t!)+(t-1)W_0\mu\le J_1$.
A proper nonempty subsum has nonzero norm with logarithm at most $dJ_1+dW_0\mu=dJ_2$.
The nonempty proper support of $XL'$ gives $\gamma L'(\gamma)\ne0$ by rational minimality, so each zero of $L$ on $\Omega$ is simple.

Now $s,J_0,J_1,J_2\le x^{o(1)}$, $W_0\le x^{3+o(1)}$ and $B^{s-1}\le\sqrt M$.
The half-open cubes give $j\le B^{t-1}$, so simultaneous zero residues would put all exponents in multiples of $M/\gcd(M,j)>W_0$, contradicting the degree of that power of $\alpha$.
Thus $L_1$ has nonempty proper support and nonzero norm.
Even when $j$ is a local nonunit, the congruence with $jXL'$ bounds each truncated derivative valuation by the valuation of $L_1(\gamma)$.
Using its norm retains the content of $L'$ and costs at most $d(u-\log B+J_2)$.
The floor costs at most $\log 2$ in $\log B$, and $s(J_2+\log 2)=o(u)$ gives (11).

### Projection and substitution

The product of the three lifts has diameter at most $6\sqrt n R$ and nonzero image.
Its logarithmic length with finite contributions is at most $4sH+J_1+3\log s$ by the row maxima and subadditivity.
Thus $\log(2+J)=O(\kappa^2)$ and C1028 v9 at $\eta=x^{-10}$ gives (12), since $n=O(\kappa)=o(\sqrt{\log x})$.
I checked the two uses of (A) separately.
The divisor comparison costs $\eta$ for a single geometric factor, and the comparison of radicals bounds the full excess multiplicity after specialization by height $\eta$.
In particular, at a root of multiplicity $j$ in $A_w$ shared with a distinct factor, the radical upstairs contributes at least $j+1$ before the radical downstairs removes one.
At an unshared root the pole order is $j\operatorname{ord}_A D_0>j\operatorname{ord}_A Q$, impossible on $\Omega$ and chargeable to (1) elsewhere.
This bounds the height of each excess factor by $2\eta+A_0(\log x)^{-3/2}$, allowing height-zero roots.

A functional nonconstant on its support has positive integral width at most $Z$ among the spanning functionals of v9.
In rank at least two the prime interval above $\lceil2\log(2+Z)\rceil$ bounds the least eligible prime in C955 v1 by $6\log(2+Z)$.
The resulting lower bound $\log 2/(192\log(2+Z))$ exceeds the preceding upper bound eventually by (12).
Rank one gives binomials in primitive directions over the algebraic closure.
Multiplication within each coset of a direction preserves the entire divisor with multiplicities.
Hence the coset of a fixed support exponent of $\widehat V$ gives a single $H_i$ divisible by $D_i$, with a second exponent on that line.
There are at most $s-1$ such lines, and the functional bounds the span in primitive steps by $Z$.

The integer construction in C147 v311 uses compatible equations at $w$ and excludes only hyperplanes missing $w$.
The pivot minor and the grid in the free coordinates give the stated bound also at full rank, when the solution is unique.
Every short zero relation survives, so $w'$ kills the lattice defining $\Gamma$ and (A) applies.
The chosen representatives stay distinct since all their differences lie in the tested ball.
As $dW_0<T_0$, the differences on the lift of $L$ are unchanged.
Reversal preserves divisibility and degree on each line and the two surviving positions give $1\le T_i\le N$.
Taking logs in $N\le2nR T_0(2nR_*)^{O(n)}$ after division by $d$ costs at most $\log(2+u)+O(\log x+n\log(2nR_*)+\log(2R))$, giving (14).

### The two height bounds at block gaps

The edges at distance at most $T_0$ are preserved in both directions with their signed differences.
Each component translates as a whole, with different components separated by gaps greater than $T_0$ even if their order changes.
Deleting positions preserves this separation.
At a cut from $a$ to $a+b$ the two expressions for the lower sum give the archimedean factor $|\sigma\gamma|^a\min(1,|\sigma\gamma|^b)$ in addition to the term count and coefficient maximum.
The mean of the first logarithm is zero for a unit and the second contributes $-b\mu/d$.
At finite primes the coefficient maximum suffices.
Thus any nonzero lower value forces $b\mu/d\le h_{\rm coeff}+\log s$.

For either translation list and either row the Vandermonde matrix on occupied exponents bounds the order $b_0$ by $s-1$.
At step $i<b_0$ all terms differentiating a translating monomial vanish by the previous block identities.
The remaining row has projective height plus the term count cost at most
\[
  2sH+i\log(1+sT_0)+\log s .
\]
Indeed its multipliers are integers from exponents internal to each block, of size at most $(1+sT_0)^i$.
The cuts force separate vanishing, with disjointness handling an identically zero row.
The minimum block order equals $b_0$ since a larger minimum would raise the total order.
This gives the same two orders $l,l-1$ before and after the move, separately at each root.

In $X=\gamma e^z$ the quotient of the first nonzero Taylor coefficients is $l\theta^{l-1}U(\gamma)/\theta^l V(\gamma)$, giving (15).
For fixed $\gamma$ the mixed row has at most $s$ positions, including any overlap between $U$ and $V$.
Relative to the original joint maximum its finite multiplier is at most $\max(1,|c_\gamma|_{\mathfrak p})$ and its archimedean multiplier at most $2sM(1+sT_0)^s\max(1,|\sigma c_\gamma|)$.
The height plus the cut cost is at most
\[
  2sH+h(c_\gamma)+u+\log(2s^2)+s\log(1+sT_0).
\]
This dominates the earlier derivative bound, including $i=0$.
It is at most $u+x^{1+o(1)}$ since $\log(1+sT_0)=O(x)$.
Voutier gives $T_0\mu/d\gg(1+u)x^7$.
Thus (16) gives the identity block by block for the original translates, and the preserved orders remove the lower derivatives on translating again.
The argument uses the one equality for the chosen $\gamma$ under all embeddings of its data and allows unrelated coefficients at the other roots.

### Finite losses and the final contradiction

Further cancellation after substitution leaves $PD_*$ dividing $LD$, giving (17).
The unchanged coefficient lists give exactly the same finite norm for both fractions, so the positive valuation deficit $r_{\mathfrak p}$ costs at most $H$ after weighting.
With primitive local denominator $P D_{*,\mathfrak p}$ this makes $\pi^{r_{\mathfrak p}}N_{\mathfrak p}$ integral.
The coordinate $X-\gamma=\gamma t$ gives $M N_{\mathfrak p}(\gamma)=c_\gamma\gamma P'(\gamma)D_{*,\mathfrak p}(\gamma)$.
The loss at this pair of prime and root is at most $r_{\mathfrak p}+\max(0,v_{\mathfrak p}(c_\gamma))$.
Negative valuations strengthen the bound.
For each fixed root the weighted positive valuations above $M$ are bounded by the finite part of $h(c_\gamma^{-1})$.
Summing these coefficient losses over roots costs at most $d x^{\delta/2}$, in addition to the $dH$ allowance for the valuation deficits.

By multiplicativity the quotient of $(L/P)D_{\mathfrak p}$ by $D_{*,\mathfrak p}$ has norm at most one.
Its evaluation at a unit is integral, so $L'(\gamma)=P'(\gamma)(L/P)(\gamma)$ gives the lower bound in (20) before summation.
Truncating each nonnegative valuation preserves a lower bound at most $a_{\mathfrak p}$, including an infinite valuation of $D_{\mathfrak p}(\gamma)$.
The derivative keeps its content and the product $D$ uses primitive representatives.

Take $k=\lceil x\rceil$ once for the full product, with cost $(dx+2(d-1)H)/(2k)=O(d)$.
Subadditivity follows by mapping the quotient by the second factor onto the first principal ideal modulo the product.
The empty product has zero length.
In C1028 v10 take $F=L$, $W=W_0$, norm parameter $J_2$ and $B_0=\lceil\exp(x^{\delta/2})\rceil$.
The proper subsum in its approximation step is nonempty because of the constant term, and proper in the large period case by the full power degree hypothesis.
Its multiplication determinant bounds its length independently of the cutoff.
The local separation cost uses the exponent differences of one $H_i$ with $r\le s$ terms and top exponent at most $Z$.
Nonunit roots give invertible primitive factors locally and repeated unit roots are counted with multiplicity.
The separation classes have at most $r-1$ members each, and the scaled class modules together form a subquotient of the original quotient.
Consequently the cost of the same proper subsum is multiplied by at most $r-1$ across all classes.
Thus only the two width terms acquire $k$ from $\log(M^k)$, and $2(r-1)^2\binom r2\le2s^4$ gives (21).

The first width term has logarithm at most $-x+x^{\delta/2+o(1)}$.
The second has logarithm at most $-x^{\delta/2}+2x^{\delta/3}+x^{o(1)}$, and the remaining fraction is at most $x^{-\delta/2+o(1)}$.
All are $o(s^{-2})$ for each fixed $0<\delta\le1$.
Summing over at most $s-1$ directions and using $s(H+1+x^{\delta/2})/u\to0$ bounds the sum of the remaining terms on the right of (20), excluding the derivative, by $o(du/s)$.
This contradicts the saving $du/(3s)$ in (11) and proves the uniform bound.

### Phase weights and records

Distinct unit nodes and nonzero weights give the required simple poles and multiplicative coefficients $w_y/M$.
The expansion at zero has constant zero and coefficients $-M^{-1}\sum_y w_y y^{-j}$ for $j\ge1$.
The congruences through $n_E$ therefore give every coefficient of $Gf$, including the possible term of degree $n_E$, by convolution with the integral $G$.
This is the triangular calculation at zero, with the factor $X$ in the numerator accounted for.
Monicity gives finite joint maximum one, and averaging the root formula for $G$ gives $\sum_E h(y)$.

At each embedding the phases still have modulus one.
On the circle the inner terms use $1/(1-y\bar z)$ and the outer terms use $1-1/(1-z/y)$.
Splitting real and imaginary parts by sign on each list gives eight positive kernels up to unit scalars and one constant, with each mass and the constant modulus bounded by $n_E/M$.
Each kernel has nonnegative real part, so $|1+\mathcal K|$ dominates both one and $|\mathcal K|$.
The reduced numerator and denominator of $1+\mathcal K$ have no zeros in the open disk and are nonzero at zero.
Centered Jensen on each gives mean log modulus of the quotient $\log(1+\mathcal K(0))$, with integrable boundary singularities.
Conjugating the circle variable preserves the mean.
The nine-term product bound therefore costs $\log 9+9\log(1+n_E/M)$, which yields (3).

The degrees of shrinking strict records tend to infinity by the coefficient bounds at fixed degree.
Removing a zero root or selecting a proper factor of positive measure would contradict strictness.
Below $\log 2$ the root formula then forces the constant coefficient to have modulus one.
For a degree drop put $K_1=\mathbb Q(\alpha)$, $L_1=\mathbb Q(\alpha^j)$ and $\xi=N_{K_1/L_1}(\alpha)$.
The extensions of each embedding of $L_1$ give equal moduli of $\alpha$, so the positive parts of their log moduli sum to the positive part of the corresponding log modulus of $\xi$.
The minimal polynomial of this unit has smaller degree and measure $\mu/[L_1:\mathbb Q(\xi)]>0$, contradicting strictness even at equality with $\mu$.
Thus every positive power preserves degree.
Under the correction budget the sum of heights is $o(1)$, and $n_E/M\le\log\log x$ makes the remaining cost $o(\log\log x)$, contradicting (3).

### Source evidence and limits

I checked the cited fixed Claim decisions and their mathematical interfaces, including the common box and rational descent covered independently in R2861.
The C904 v309 body through its final prose newline matches the digest in that finding.
R515 records self-review of the norm argument, which I checked directly.
I found the local source evidence sufficient at the scopes below.
Den09 supplies the normalization and Hay59 (1.2) supplies the centered formula with the boundary argument despite the electronic theorem display issue.
The Mil22 statements suffice for the fixed field and the uniform conjugate orbits.
The cube argument, the gap bound and the monic discriminant estimate are proved locally.

I accepted Voutier's Corollary 2 and Henk's Theorem 1.3 at statement scope, applying the latter to the projected lattice and its dual in their span.
I used the recorded RS17 v3 translate and inclusion checks for Gaussian overlap, and the Erd32 interval with its inspected endpoints for the two prime choices.
I did not re-audit the original source proofs, the numerical work for Voutier or the central binomial estimates for Erd32.
The explicit upper bound on $\log(2+u)$ supplies the scale used here without the asymmetric alternative of v12.
The result gives a necessary cost for corrections and leaves their construction open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v19 comparison with v12](../../claims/Yin_C_G1028_v19.md#origin) | I distinguished the two coefficient ranges and the change to individual valuations. |
| [Finding](#finding) | [C1028 v19 statement](../../claims/Yin_C_G1028_v19.md#statement) | I checked (1) and (2) for every presentation with the stated power degrees, heights and modulus range. |
| [Finding](#finding) | [C1028 v19 phase statement](../../claims/Yin_C_G1028_v19.md#phases) | I checked (3), the moment range and the strict record exclusion. |
| [Finding](#finding) | [C1028 v19 local comparison](../../claims/Yin_C_G1028_v19.md#comparison) | I checked (4)–(8) including the cokernel, simultaneous powers, ramification and fixed content. |
| [Finding](#finding) | [C1028 v19 integer relation](../../claims/Yin_C_G1028_v19.md#relation) | I checked (9)–(10), the two minimality conditions and the simple zeros of the relation. |
| [Finding](#finding) | [C1028 v19 derivative](../../claims/Yin_C_G1028_v19.md#derivative) | I checked the residue vector and the saving in (11) at all primes together. |
| [Finding](#finding) | [C1028 v19 denominator factors](../../claims/Yin_C_G1028_v19.md#factors) | I checked the height budget, excess multiplicities and all line divisors in (12)–(13). |
| [Finding](#finding) | [C1028 v19 substitution](../../claims/Yin_C_G1028_v19.md#move) | I checked preservation of the short differences and the size bound (14). |
| [Finding](#finding) | [C1028 v19 gap estimates](../../claims/Yin_C_G1028_v19.md#blocks) | I checked both translation lists and the mixed identity (15) with the full cost in (16). |
| [Finding](#finding) | [C1028 v19 finite losses](../../claims/Yin_C_G1028_v19.md#loss) | I checked (17)–(20) separately for each root and prime before summing. |
| [Finding](#finding) | [C1028 v19 larger modulus](../../claims/Yin_C_G1028_v19.md#sum) | I checked the normalization in (21) and the contradiction with (11). |
| [Finding](#finding) | [C1028 v19 phase calculation](../../claims/Yin_C_G1028_v19.md#circle) | I checked integrality, the nine terms, Jensen and the passage to strict records. |
| [Finding](#finding) | [C1028 v19 source limits](../../claims/Yin_C_G1028_v19.md#scope) | I checked the stated source depth and the restriction on the modulus. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked field invariance, the Gauss norm and the three terms of (7). |
| [Finding](#finding) | [C904 v309 common box](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable presentation at the actual joint height. |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) on the denominator subvector with its rational divisor. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds on the retained rows. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for total mass at most two and the exterior row count. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked inclusion, rescaling and the two-copy rotation in (3). |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked its independent coverage of the v309 common box and rational rows. |
| [Finding](#finding) | [C1028 v11 width](../../claims/Yin_C_G1028_v11.md#width) | I checked the integer norm across a gap and the bound on the span. |
| [Finding](#finding) | [C1028 v11 minors](../../claims/Yin_C_G1028_v11.md#derivative) | I checked (7) for a primitive relation of rationally minimal support. |
| [Finding](#finding) | [C1028 v9 heights](../../claims/Yin_C_G1028_v9.md#heights) | I checked additivity and the sum over nonzero roots with multiplicity. |
| [Finding](#finding) | [C1028 v9 projection](../../claims/Yin_C_G1028_v9.md#statement) | I checked both estimates in (A) for the product of the three lifts. |
| [Finding](#finding) | [C1028 v9 directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the spanning functionals, line count and width bound. |
| [Finding](#finding) | [C1028 v9 scales](../../claims/Yin_C_G1028_v9.md#size) | I checked the radius and width costs at the chosen precision. |
| [Finding](#finding) | [C955 v1](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) for a geometric irreducible of rank at least two in a positive integral direction. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#vector) | I checked the integer solution of (6) including the excluded values and its size. |
| [Finding](#finding) | [C904 v286](../../claims/Yin_C_G0904_v286.md#cut) | I checked the product formula for a Laurent row at a positive-height unit. |
| [Finding](#finding) | [C345 v250](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the attribution to Lenstra, Proposition 2.3, and the two-sided gap argument. |
| [Finding](#finding) | [C1028 v10](../../claims/Yin_C_G1028_v10.md#global) | I checked (8)–(10) with the full line multiplicities and the powered modulus. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#moments) | I compared the triangular identity (8) at infinity with the direct expansion at zero. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the positive real part and logarithmic mean argument for each kernel. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the lower-degree competitors and the norm descent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) with the multiplicity of each embedding of the norm field. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-reviewed norm identity and its degree and unit hypotheses. |
| [Finding](#finding) | [C1028 v12 statement](../../claims/Yin_C_G1028_v12.md#statement) | I compared the first alternative of (3) and its common numerator with v19. |
| [Finding](#finding) | [C1028 v12 parameters](../../claims/Yin_C_G1028_v12.md#scales) | I checked the use of (7) at the given height. |
| [Finding](#finding) | [C1028 v12 derivative](../../claims/Yin_C_G1028_v12.md#circuit) | I checked the adaptation of (9) to the individual truncated valuations. |
| [Finding](#finding) | [C1028 v12 factors](../../claims/Yin_C_G1028_v12.md#directions) | I checked the use of (10)–(13) for the excess denominator. |
| [Finding](#finding) | [C1028 v12 blocks](../../claims/Yin_C_G1028_v12.md#orders) | I checked how (15)–(16) change for a coefficient fixed at one root. |
| [Finding](#finding) | [C1028 v12 congruence](../../claims/Yin_C_G1028_v12.md#lengths) | I compared the common unit congruence with the local evaluation argument. |
| [Finding](#finding) | [C1028 v12 scope](../../claims/Yin_C_G1028_v12.md#limits) | I checked that the asymmetric height input belongs to the other alternative. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability Haar conventions in Section 1. |
| [Finding](#finding) | [Den09 U001 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zeros at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with boundary zeros for both polynomials of the reduced quotient. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order of a rational prime and the absolute residue norm in Section 2. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height convention including denominators. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the attribution and logarithmic form of (33). |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 for the nontorsion root of degree at least two. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field, fixed field and orbit statements. |
| [Finding](#finding) | [EPF26](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the recorded Dirichlet statement in Lecture 10, page 8, as attribution. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3 at the recorded Gaussian normalization. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean specialization of Theorem 1.3 in the real span. |
| [Finding](#finding) | [Erd32 U001](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the prime interval endpoints used for the directional lower bound. |
