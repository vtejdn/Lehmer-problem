---
author: Yin
---

# Independent review of cyclotomic corrections to a logarithmic derivative

## Finding

At 2027-01-01T11:25 UTC I found no mathematical gap in the entire [working candidate C1028 v1](../../claims/Yin_C_G1028_v1.md#statement) at SHA-256 `A88EE6507D54B57D5E6918047DE284D58585CCF292E37FEE72B2BE289980AEA1`.
The finite bounds, both support estimates for shrinking records, the circle cost and the examples hold with the stated quantifiers.
A circle cost of $o(\log(1/\mu))$ along a subsequence of every shrinking record sequence would imply a uniform gap, and the proof leaves the existence of those corrections open.
This finding covers the intermediate Claim alone and gives no Task verdict.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the mathematical objective, the questions for review and the main agent's startup facts.
I formed my initial findings from the candidate and the mathematical portions of its inputs with assessment histories withheld.
I then checked the relevant decisions, the norm proof situated after the decisions in C231 v1, the cited review evidence and the local source inspections.
I received no development discussion, author defense or prior verdict on the candidate.

### The two support estimates on a primitive set

Reduction of exponents on a full cyclic group and collection of equal terms leave distinct bases for the evaluation matrix.
Any block of $k$ consecutive powers gives an invertible matrix for $k$ such bases, since evaluation on them is injective in degree below $k$.
Each block contains a nonzero value and each such value belongs to $k$ blocks, so the fraction is at least $1/k$, also on a coset after rescaling.
The field characteristic permits all roots of orders dividing $a$ to be distinct.
The product of primitive sets for coprime orders agrees with the primitive set for the product, and the two projections are power maps by the Chinese remainder theorem.

For $a=1$ the fraction is one.
When $q$ occurs once, subtracting a shortest list from every list preserves the function on $U_q$ and kills at least that index.
The nonzero evaluation forces at least one surviving difference on $U_b$.
For $k$ surviving differences, the discarded lists cost at least $(q-k)m$ terms and subtraction adds at most $km$ terms.
The shortest survivor therefore has size $u\le s/k$ for $k\le q/2$ and $u\le2s/q$ otherwise, using $m\le s/q$ in the second range.
At any point where it survives, deleting the identity from the full group leaves at least $q/k-1$ nonzero values.
There is also at least one such value because a nonzero polynomial of degree at most $q-1$ vanishing on $U_q$ has every coefficient equal and nonzero.
The forced zero coefficient precludes this case.
With $\beta=1+\epsilon$, the two bounds for the fraction are respectively at least $\gamma_q k^{-\beta}$ and $\gamma_q(2/q)^\beta$.
Multiplication by the inductive bound for the chosen difference gives the claimed factor $\gamma_q s^{-\beta}$ times the product over primes dividing $b$.
This includes $q=2$ and an empty shortest list.

For $q^e$ with $e>1$, every preimage of a point in $U_q$ under $w\mapsto w^{q^{e-1}}$ has order $q^e$.
Each fiber is a coset of the group defined by $X^{q^{e-1}}=1$ and carries the full cyclic estimate.
Among $g_0$ surviving coefficient functions one has at most $s/g_0$ terms.
Induction on $qb$ followed by the fiber bound contributes $g_0^{\beta-1}s^{-\beta}$ times the prime product for $qb$, with each prime counted once.
The extra factor is at least one.
For fixed $\epsilon$, only finitely many $k>1$ have $k^\epsilon<2$, and each of their ratios in the minimum tends to $k^\epsilon>1$.
The remaining ratios are at least one for $k\le q/2$, and $(q/2)^\beta/(q-1)$ tends to infinity.
Thus the global product is positive, and $k(q-k)\ge q-1$ and $q^2\ge4(q-1)$ give exactly one for $\epsilon=1$.

### Recovering the roots and allowing repeated poles

The constant term of $\bar P$ excludes zero, and $p>d$ makes the residue $-m_\eta$ of $(\bar R/\bar P)dX/X$ nonzero at every root.
This follows by writing $\bar P=(X-\eta)^{m_\eta}U$ with $U(\eta)\ne0$.
The quotient has a simple pole at each such point, so the least common multiple of the orders gives a valid denominator $1-X^N$ even with repeated roots.
The constant term of $\bar R$ is nonzero and the reduced cyclotomic product is nonzero, forcing $s>0$.

For $p\nmid b$, divisor induction in $X^b-1$ gives the simple primitive roots.
The quotient of the two substitutions into $\Phi_b$ reduces by Frobenius to the power $p^i-p^{i-1}$ of $\bar\Phi_b$.
Consequently the multiplicity $k_a$ is constant throughout $U_a$ and is positive for every occupied order.
Clearing Laurent exponents by a monomial preserves orders there.
The order of the numerator at a root is exactly $k_a-1$ and at every other primitive point is at least $k_a$.
The indicated Taylor coefficient detects exactly the roots even if $k_a\ge p$, since no factorial is divided out.
Each original monomial supplies at most one term.

All denominators in (5) remain nonzero under reduction and differentiation commutes with reduction of these fractions.
In $d\bar J$ a residue could only come from differentiating the constant Laurent term, which contributes zero.
For the other terms $X=\eta(1+u)$ gives $dX/X=du/(1+u)$.
If $a\mid n_j$, the denominator before raising it to $l_j$ has order $p^{\operatorname{ord}_p n_j}$, and the factor $(1+u)^{v_j-1}$ expands at zero even for negative shifts.
The residue is therefore a scalar independent of the chosen primitive point times $\eta^{v_j}$.
For $a\nmid n_j$ it is zero.
Summation represents the same nonzero residue function at each occupied order with at most $S$ monomials, including after any cancellations.
This proves the substitution of $S$ throughout the support argument.

### Records and the discriminant estimate

The ceiling $\log 2$ gives the finite coefficient bound $2\binom ji$ at degree $j$, including the leading coefficient.
Thus failure of the unrestricted gap supplies strict decreases tending to zero.
Below that ceiling the leading coefficient has absolute value one, and strictness excludes zero roots.
By additivity and nonnegativity on integer factors, a proper factorization would give a lower degree factor of positive measure at most $\mu$, again violating strictness.
The absolute constant coefficient is at most $\exp(\mu)<2$.
After the sign choice, Smyth's strict threshold gives reciprocity eventually, since the nonzero root is an algebraic integer different from one.
The fixed points of inversion would give linear torsion factors, so the degree is even and the constant term is one.

For $K=\mathbb Q(\alpha)$ and $D=\mathbb Q(\alpha^n)$, all extensions of an embedding of $D$ give the same modulus on $\alpha$.
For $\gamma=N_{K/D}\alpha$ this gives $\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|$ at each embedding $\tau$ of $D$.
Thus $\mu=[D:\mathbb Q(\gamma)]m(\gamma)$, counting each embedding of the norm field with its full multiplicity.
A proper subfield $D$ would give an integral unit of smaller degree with positive measure at most $\mu$, contradicting strictness even at equality.
This proves the all-power hypothesis needed in C904 v302.

The candidate's $\Delta$ is $E(P)$ of C933 v233.
Its (1) applies to monic irreducible units at sufficiently small positive total measure.
In fact the records already meet (8) there with auxiliary parameter $X=1/\mu$ and $y=X^{2/3}\log X$.
All the prime relative degrees equal one, so the weight is $\pi(2y)-\pi(y)\sim(3/2)X^{2/3}$ by the modulus-one estimate.
This prime interval is independent of the prime chosen for (1) of the candidate.
In the remainder argument $k=\lfloor\delta X^{1/3}\rfloor$ with small fixed $\delta>0$ permits $k^2/2\le W\le k^2$ and $u=k^2$.
The monic resultant gives the lower term $2kW\log y$, and sampling and the row norm bound cost $O(k^3+k^2\log X)$ besides the deficit and radial terms.
In units of $kW\log X$ the larger radial bound is $8(1+k)X^{-1/3}$, below $1/4$ eventually for $\delta\le1/100$.
The other errors tend to zero in those units and $k^2+W\le3W$.
This confirms the factor $\mu^{-1/3}L$ with an absolute constant in the range actually used.

At the selected prime, multiplication by $P'$ has absolute determinant $|\operatorname{disc}P|$ by evaluation.
Modulo $p$ its kernel is the ideal generated by $\bar P/\gcd(\bar P,\bar P')$ in the quotient by $\bar P$.
Every multiplicity drops by one under differentiation, giving nullity $d-r$.
A lifted basis change has determinant prime to $p$, so divisibility of the corresponding $d-r$ image columns gives $\Delta\le\log(d/p)+x\le x$.
Thus (9) makes the positive part in C904 v302 equal to $\Delta$ eventually.

Every distinct root of order $a$ qualifies once at precision and multiplicity index one because its lift reduces to a zero of $\bar P$.
The sets are finite, have orders prime to $p$ and include repeated roots just once.
The two weights are $x$ and $(\log p/d)\sum_a b_a^2/\varphi(a)$.
The latter is at least $c_\epsilon x/s^{1+\epsilon}$ by summing (2) with weights $b_a\log p/d$.
The divisor average in C904 v302 allows every positive integer $t$ with this same selection.
For $t=\lceil\sqrt{x/\mu}\rceil$, the bounds $x\ge\Delta\gg\mu^{-1/3}L$, $t^2\mu\le4x$ and $\log t\le\log2+(\log x+L)/2$ make the right side of (11) uniformly $O(x)$.
Consequently $s^{1+\epsilon}\gg_\epsilon\sqrt{x/\mu}$, giving both powers of $\mu$ and $L$ in (4), including the absolute estimate at $\epsilon=1$.
Taking the lower limit for each fixed $\epsilon$ before sending it to zero gives $2/3$ as a lower bound.
Exactly the same argument applies to $S$.

### The two circle costs

Reduction gives integrality of $Y$, and $pY(\alpha)=C(\alpha)\alpha P'(\alpha)$ is nonzero at every root by separability and exclusion of torsion.
Thus all nonzero nontorsion poles form the single simple class $P$.
The integral pair has joint coefficient maximum one at each finite prime because $PC$ has leading coefficient of modulus one.
Factoring $|PC|$ out of the archimedean maximum almost everywhere gives $H=\mu+I(Y/(PC))$, since $m(C)=0$.
Monomial shifts and a common sign preserve the height and these pole orders.

Logarithmic differentiation of reciprocity gives $B(z)=-B(1/z)$, so reality of the coefficients makes $B$ purely imaginary on the regular circle.
For $|\alpha|\le1$, $z/(z-\alpha)$ is the conjugate of $1/(1-\bar\alpha z)$ there.
For $|\alpha|>1$ it equals $1-1/(1-z/\alpha)$.
Both give the imaginary part used in $\Im B=-g\Im K$.
The nonnegative real part of $K$ on the regular boundary bounds $\max(1,|B|/p)$ by $|1+(g/p)K|$.
The reduced numerator and denominator of $1+(g/p)K$ have no zeros inside the disk.
The centered formula gives mean log modulus $\log(1+g/p)$, with integrable boundary singularities.
In $Y/(PC)=E/(pC)-g/p+B/p$ the constant costs zero since $p>2g$.
The triangle bound in both directions therefore costs at most $\log3+\log(1+g/p)$.

Over $\mathbb Q$ the unique embedding and survival of every root let C904 v309 (7) select the full class with weight one.
In the short presentation the positive order difference depends on the full vector of orders and vanishes on the zero vector.
Its nonempty selection meets C147 v303 (2), and $Z\ll e^{12H}$ gives $(\log(2+Z)/Z)^3\gg(1+H)^3 e^{-36H}$ by monotonicity.
This argument is independent of the bounded length theorem used for C904 v309 (3).
Taking logarithms yields $36H\ge L+3\log(1+H)-O(1)$.
First $H\ge L/36-O(1)$, then $\log(1+H)\ge\log L-O(1)$.
Subtracting $\mu$ and the bounded comparison cost proves the last line of (4).

### The examples and their range

For fixed $\ell$, a prime divisor of $1+M+\cdots+M^{\ell-1}$ cannot divide $M$.
The construction excludes all small primes, including $\ell$, so $M$ has order exactly $\ell$ there.
For every fixed nonzero character the cleared polynomial has distinct exponent positions $u-1$ and $u-1\pm j$ for $1\le j<u$.
It is nonzero and of degree at most $2u-2<\deg\Phi_\ell$.
Irreducibility and a cleared Bézout identity exclude a common root outside a finite set of primes independent of the choice of $\xi$.
The complete geometric average then vanishes.
Uniform approximation of a continuous nonnegative function with positive integral supported inside the open box proves (12) for fixed $\ell$.
There is no uniform threshold in $\ell$ required here.

The factors $X^h-\xi$ and $X^h-\xi^{-1}$ give $2h$ distinct roots since $0<h<p$ and $\xi\ne\xi^{-1}$.
The inequalities for $h$ give the strict degree range.
For $Z=X^h$ and $a_0\in\{\xi,\xi^{-1}\}$ the corresponding term is $h-hZ/(Z-a_0)=h/(1-Z/a_0)$.
Expanding the two geometric numerators over $1-Z^\ell$ gives exactly the sign and factor $h$ in (13).
No $t_j$ vanishes because the odd order subgroup excludes $-1$.
Thus both support sizes are $\ell$.
An order $a$ can occur exactly when $a/\gcd(a,h)=\ell$.
For $a=\ell^v b$ with $\ell\nmid b$, each nonzero exponent modulo $\ell$ has $\ell^{v-1}\varphi(b)$ unit lifts modulo $a$.
The two selected images give the fraction $2/(\ell-1)$ even if $\ell\mid h$.

Pairing $j$ and $\ell-j$ leaves only $0,u,u+1$ uncontrolled by (12).
The sum of the coefficient moduli of $E/p$ is at most $(\ell-3)/\ell+3/2<5/2$.
Since $\int\log|C|=0$ and $|C|\le2$, the mean negative part equals the mean positive part and is at most $\log2$.
Subadditivity of the positive logarithm under multiplication gives $I(E/(pC))\le\log5$.
Together with (3) this bounds the excess $H-\mu$.

Both congruences for $P_0$ respect reversal and the monic end coefficients, and $p$ is odd.
The integral recurrence realizes the symmetric Laurent coefficients in the trace variable.
The perturbation has exponents from $1$ to $2h-1$ and coefficients divisible by $4p$.
Consequently $P_N(X+1)$ is monic with reduction $X^{2h}$ modulo two and constant term $2$ modulo four.
The monic Eisenstein criterion at two and invertibility of translation prove irreducibility for every $N$.

For large $N$ opposite endpoint signs give $h-1$ distinct bounded real trace roots in disjoint intervals.
The remaining root counted with multiplicity is real and tends to positive infinity by the coefficient of degree $h-1$.
The interior traces yield unit circle pairs, and the escaping trace gives the only two roots off the circle, a positive reciprocal pair.
Hence $m(P_N)=\log\lambda_N\to\infty$ at fixed $p,\ell,h$.
For each $j\ge1$ a relative embedding $\sigma$ fixing $\lambda_N^j$ satisfies $|\sigma(\lambda_N)|^j=\lambda_N^j$, so $|\sigma(\lambda_N)|=\lambda_N$.
Uniqueness leaves only the identity on $\mathbb Q(\lambda_N)$.
Separability gives relative degree one and conjugating the field equality proves degree $2h$ for every power of every root.

The fraction depends only on the reduction, so (2) forces both lower bounds in the last section for every permitted correction and for every representation (5).
The example controls the cost of one lift as $\ell$ varies and allows arbitrarily large original measure.
Along shrinking records (4) excludes cost $o(L)$ on any subsequence, giving the stated sufficient condition by contradiction.

### Evidence and limits

I found the source identifications and inspection depths adequate for these uses.
I used the local inspections at the editions and passages bound below without rereading the external originals or repeating every upstream proof.
Den09 supplies the normalization and the one-variable sum follows from Hay59 after removing central zeros.
The constant endpoint in Smyth's coefficient lemma is outside the proof branch used.
I used cyclotomic irreducibility, the prime estimate and Voutier's bounds at statement depth.
The prime estimate retains ineffective constants, and the cited Voutier evidence leaves the determinant proof and numerical parameters unchecked.
The Fejér argument uses only qualitative convergence.

The mathematical bodies through the last prose line with one final newline agree with the digests in R1890, R2817, R2790, R2861, R2544, R2829 and R2871 for their respective inputs.
R515 records a self-review of C231, and I checked the norm calculation directly as well as the separate coverage in R1890.
I treated the periodic lift and the earlier characteristic-two extraction as context and left development history and authorization outside the mathematical finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v1.md#origin) | I checked the periodic lift and the comparison with the earlier Hasse coefficient. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v1.md#statement) | I checked the normalization, finite hypotheses, uniform estimates, shifted sums and example quantifiers in (1)–(6). |
| [Finding](#finding) | [Primitive roots](../../claims/Yin_C_G1028_v1.md#primitive) | I checked both induction steps, the two ranges of surviving lists and the constants in (7). |
| [Finding](#finding) | [Occupied orders](../../claims/Yin_C_G1028_v1.md#reduction) | I checked the pole residues, existence of a lift and common multiplicity for arbitrary cyclotomic products. |
| [Finding](#finding) | [Shifted fractions](../../claims/Yin_C_G1028_v1.md#residues) | I checked exact differentials, negative shifts and denominators of arbitrary positive multiplicity in characteristic $p$. |
| [Finding](#finding) | [Support on records](../../claims/Yin_C_G1028_v1.md#support) | I checked the record reduction, (9)–(11), simultaneous selection, optimization and order of limits. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1028_v1.md#height) | I checked the finite maxima, all pole orders, both circle inequalities and the logarithmic correction. |
| [Finding](#finding) | [Prime and coefficients](../../claims/Yin_C_G1028_v1.md#choice) | I checked prime existence, the character obstruction and qualitative approximation for fixed $\ell$. |
| [Finding](#finding) | [Reduction and cost](../../claims/Yin_C_G1028_v1.md#example) | I checked (13), separability, the two support counts, the exact fraction and the bound $\log5$. |
| [Finding](#finding) | [Integral realization](../../claims/Yin_C_G1028_v1.md#lift) | I checked both congruences, irreducibility, trace roots, escaping measure and degrees for all powers. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G1028_v1.md#limits) | I checked the universal support obstruction and the subsequence implication for the unrestricted gap. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) | I compared the integral prescription over a period with the more general rational congruence. |
| [Finding](#finding) | [C883 v17](../../claims/Yin_C_G0883_v17.md#hasse) | I checked the characteristic-two comparison and the different coefficient index needed at a pole. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment over all integer polynomials and the properties of strict drops. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm and embedding counts in (17)–(19) at a hypothetical degree drop. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I checked the total measure, deficit sign and uniform smallness range of (1). |
| [Finding](#finding) | [C933 v233 row bound](../../claims/Yin_C_G0933_v233.md#powers) | I checked the evaluation identity and the deficit term in (7). |
| [Finding](#finding) | [C933 v233 weights](../../claims/Yin_C_G0933_v233.md#weights) | I checked (8) with every prime relative degree one and the sampling and radial errors. |
| [Finding](#finding) | [C933 v233 prime count](../../claims/Yin_C_G0933_v233.md#induction) | I checked the prime interval and the absolute choice of the weight threshold for records. |
| [Finding](#finding) | [C933 v197 powers](../../claims/Yin_C_G0933_v197.md#powers) | I checked the column inclusion in (2) and separation of the powered minimal polynomials. |
| [Finding](#finding) | [C933 v197 remainders](../../claims/Yin_C_G0933_v197.md#arithmetic) | I checked the monic resultant and the stacked determinant in (3)–(4). |
| [Finding](#finding) | [C933 v197 sampling](../../claims/Yin_C_G0933_v197.md#lengths) | I checked the parameters of (5) for $u=k^2$. |
| [Finding](#finding) | [C933 v197 evaluation](../../claims/Yin_C_G0933_v197.md#fibers) | I checked the factor of the discriminant in the row Gram determinant. |
| [Finding](#finding) | [C992 v10 discriminant](../../claims/Yin_C_G0992_v10.md#loss) | I checked how $p>d$ removes every invisible root and the extra error in (17). |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#statement) | I checked (1) with all occupied orders at one prime and both indices one. |
| [Finding](#finding) | [C904 v302 collisions](../../claims/Yin_C_G0904_v302.md#comparison) | I checked the use of full degree and separate collision contributions at the selected precision. |
| [Finding](#finding) | [C904 v302 average](../../claims/Yin_C_G0904_v302.md#divisors) | I checked the divisor weights, cancellation of the image bound and uniformity in $t$. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernels and centered integral in the argument for (10). |
| [Finding](#finding) | [C992 v10 comparison](../../claims/Yin_C_G0992_v10.md#scope) | I checked the signed identity and the surviving rational pole orbit for the generalized denominator. |
| [Finding](#finding) | [C904 v309 normalization](../../claims/Yin_C_G0904_v309.md#statement) | I checked the one-variable rational specialization of the joint height. |
| [Finding](#finding) | [C904 v309 pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the precise multiplicity and nonconstant selection hypotheses of (7). |
| [Finding](#finding) | [C904 v309 rational rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked the length bound (6) for the short relation. |
| [Finding](#finding) | [C904 v309 common shifts](../../claims/Yin_C_G0904_v309.md#box) | I checked the size of the box and the two determinant estimates at the actual height. |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked the positive order difference in (9) for the rational pair. |
| [Finding](#finding) | [C904 v309 selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the bound on $Z$, the weight on the entire simple class and (10). |
| [Finding](#finding) | [C904 v284 initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division and the projective determinant bounds (4)–(5). |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the use of signed minors to produce two nonzero polynomials. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the mass and index set hypotheses of (1)–(2) for the common shifts. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked the common specialization, length hypothesis and complete order selection for (2). |
| [Finding](#finding) | [C147 v303 degrees](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the degree ranges for the final estimate and transfer to the original vector. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the total natural logarithm in arXiv v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with leading coefficient, multiplicities and monomial shifts. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition, Part I, §1.2, (1.2), pages 3–4, for the center and boundary terms. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used factorization, integrality and the statement of irreducibility from the notes of 12 April 2017, pages 3 and 6–7. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pages 169–175 and exclusion of the constant endpoint. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked why the exceptional constant functions require separate treatment. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant normalization in arXiv v1, §2, for evaluation at all roots of a monic polynomial. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used Theorem 4 of spring 2007, page 3, at modulus one at both interval endpoints. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the author manuscript, §1, pages 1 and 3–4, for the total measure in the Theorem and Corollary 2. |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#fejer-rate) | I used qualitative approximation on a fixed torus in the HTML proof of Proposition 9 and excluded the Lipschitz rate. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses in Theorem 4.1 on pages 3–4 of the author notes for the translate at two. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review of the norm product with all embedding multiplicities. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent evidence for C933 v35 on strict drops and the norm descent. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the independent evidence for C933 v233 on the weighted estimate, constants and source limits. |
| [Finding](#finding) | [R2790](Yin_R_G2790_v1.md#finding) | I checked the independent evidence for C904 v302 on repeated reductions and the divisor average. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the independent evidence for C992 v1 on the circle calculation. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I checked the independent evidence for C992 v10 on the discriminant comparison and the kernel application. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the independent evidence for C904 v309 on (7) and (10) and the separate dependence of (3). |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked the independent evidence for C147 v303 on complete order classes and the Voutier input. |
