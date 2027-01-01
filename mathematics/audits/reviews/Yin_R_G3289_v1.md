---
author: Yin
---

# Independent review of support and height for cyclotomic corrections

## Finding

At 2027-01-01T11:27 UTC I found **no mathematical gap** in the full argument of [C1028 v1](../../claims/Yin_C_G1028_v1.md#statement) at its stated scope.
I checked the 29,821-byte working file with SHA-256 `A88EE6507D54B57D5E6918047DE284D58585CCF292E37FEE72B2BE289980AEA1`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed locator, digest, objective, operating limits and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical texts with assessment histories withheld.
For C231 v1 I initially used part D and the embedding calculation in C933 v35, since the detailed C231 argument follows its assessment history.
I then checked that argument, the relevant fixed decisions, prior findings and their bindings, and the cited local source inspections.
This finding covers the intermediate claim alone and gives no Task verdict.

### Counting nonzero evaluations

On a full cyclic group, collecting terms modulo the order leaves distinct bases for the evaluation matrix.
Any block of $k$ consecutive evaluations determines all $k$ coefficients by the Vandermonde determinant, including after a coset translation.
Each nonzero evaluation meets exactly $k$ blocks, so the fraction of nonzero evaluations is at least $1/k$.
The primitive set of order one needs only the given nonvanishing.

For $a=q b$ with $q$ prime and $q\nmid b$, subtracting the shortest coefficient list preserves evaluations on $U_q$ and leaves a zero coefficient.
If $k$ differences survive on $U_b$, the discarded lists cost at least $(q-k)m$ terms and the subtractions add at most $km$.
Thus the shortest surviving difference has length $u\le s/k$ for $k\le q/2$ and $u\le 2s/q$ otherwise, using $m\le s/q$ in the second case.
At a point where this difference survives, removing the identity leaves at least $q/k-1$ nonzero values.
There is also at least one such value because a multiple of $\Phi_q$ of degree at most $q-1$ with a missing coefficient must vanish identically.
The fractions of nonzero values on $U_q$ are at least $\gamma_q k^{-\beta}$ and $\gamma_q(2/q)^\beta$ in their respective ranges.
Each multiplied by $u^{-\beta}$ gives at least $\gamma_q s^{-\beta}$ for $\beta=1+\epsilon$.

For $a=q^e b$ with $e>1$, the fibers over $U_q$ have size $q^{e-1}$ and are full cosets.
The coprime components of $qb$ allow the separate exponents to be represented by one exponent modulo $qb$.
Induction on a surviving coefficient of length at most $s/g_0$ and the fraction $1/g_0$ on its fibers give the factor $g_0^{\beta-1}\ge1$ with no second loss at $q$.
For fixed $\epsilon>0$ only finitely many $k>1$ have $k^\epsilon<2$, and each of their ratios in the minimum tends to $k^\epsilon>1$ as $q$ grows.
For $k^\epsilon\ge2$ the ratio is at least one, the value for $k=1$ is one, and $(q/2)^\beta/(q-1)$ tends to infinity.
Thus $\gamma_q=1$ eventually, and for $\epsilon=1$ the two quadratic inequalities give this at every prime, including two.
This proves both uniform bounds in (7).

### Reduction and repeated poles

Since $p>d$, the residue $-m_\eta$ of $(\bar R/\bar P)\,dX/X$ detects every distinct root, including roots of multiplicity greater than one.
The least common multiple of the occupied orders is prime to $p$, so its binomial denominator cancels every simple pole and gives the asserted polynomial lift.
The divisor factorization for orders prime to $p$ and Frobenius for the $p$-part give a constant multiplicity $k_a$ for $\bar C$ on $U_a$.
At an occupied order regularity of $\bar E$ forces $k_a\ge1$.
A Laurent shift is a unit at every point under consideration.
The coefficient of degree $k_a-1$ in the translated polynomial therefore detects exactly the occupied points, and each original monomial supplies at most one term even when $k_a\ge p$.

All denominators in (5) remain nonzero after reduction.
A formal derivative has zero residue because the only possible contributing exponent before differentiation is zero.
When $a\mid n_j$, the substitution $X=\eta(1+u)$ supplies $\eta^{v_j}(1+u)^{v_j-1}\,du$ from $X^{v_j}dX/X$.
The denominator has order $l_j p^{\operatorname{ord}_p(n_j)}$ in $u$, independent of $\eta$, and negative shifts still give series at $u=0$.
When $a\nmid n_j$ the summand is regular there.
Consequently the residue function has at most $S$ terms and is nonzero somewhere on each occupied order, proving the same bounds for $S$.

### Shrinking records and the arithmetic estimate

The ceiling $\log 2$ bounds each coefficient of degree-$j$ competitors by the corresponding binomial coefficient times two, including the leading coefficient.
Finiteness gives minima, and failure of a gap forces infinitely many strict drops toward zero.
At a drop below the ceiling, removing a zero root or retaining a positive-measure proper factor would contradict strictness.
The leading and constant coefficients have modulus one, and Smyth's strict threshold applies eventually to the monic irreducible unit.
Inversion has no fixed conjugate, so the degree is even and the constant term is one.
If $F=\mathbb Q(\alpha^n)$ has smaller degree, all extensions of a fixed embedding of $F$ give the same modulus on $\alpha$.
For $\gamma=\mathrm N_{\mathbb Q(\alpha)/F}\alpha$ this gives $\mu=[F:\mathbb Q(\gamma)]m(\gamma)$, contradicting strictness even if the two measures coincide.
This checks every positive exponent.

Multiplication by $P'$ has determinant of modulus $|\operatorname{disc}P|$ by evaluation over the complex numbers.
Its reduction has nullity $d-r$ because every root multiplicity drops by one.
Lifting a basis adapted to the kernel preserves the determinant valuation and yields the divisor $p^{d-r}$, hence $\Delta\le\log(d/p)+x\le x$.
The deficit in C933 v233 is exactly this $\Delta$ and is eventually positive with $\Delta\gg\mu^{-1/3}L$.
Thus the positive part in C904 v302 leaves it unchanged.
Taking all distinct roots at multiplicity index and precision one gives $W=x$ and the sum of squared counts in (11), with each order counted once.
The pointwise fractions give the lower bound in (11) before any choice of $t$.
For $t=\lceil\sqrt{x/\mu}\rceil$, eventually $t^2\mu\le4x$ and $\log t\le\log 2+(\log x+L)/2=O(x)$ uniformly even for unbounded $p/d$.
Cancelling $x$ gives $s^\beta\gg_\epsilon\sqrt{x/\mu}$, and the same calculation holds for $S$.
Substitution of the deficit bound gives the powers of $\mu$ and $L$ in (4).
Taking the lower limit for each fixed $\epsilon$ before sending it to zero requires no uniform control of $c_\epsilon$ near zero.

### The signed height

Cross multiplication gives integral $Y$, and $pY(\alpha)=C(\alpha)\alpha P'(\alpha)$ is nonzero by separability and the exclusion of torsion and zero.
Thus the full simple pole class off zero and the roots of unity is precisely the root set of $P$.
The leading coefficient of $PC$ is a unit at every finite prime, so each joint finite maximum is one.
Factoring $|PC|$ out of the circle maximum almost everywhere gives $H=\mu+I(Y/(PC))$ with logarithmically integrable singularities.

Reciprocity and reality give $\Re(zP'/P)=g$ at regular circle points.
For each root the imaginary part of $z/(z-\alpha)$ is that of $-1/(1-\overline{b_\alpha}z)$, by conjugation for $|\alpha|\le1$ and subtraction from one for $|\alpha|>1$.
Thus $|B|=g|\Im K|$, and the nonnegative boundary real part gives $\max(1,|B|/p)\le|1+(g/p)K|$.
The centered formula applied separately to a reduced numerator and denominator gives mean logarithm $\log(1+g/p)$ since the open disk contains no zero or pole.
The exact signed difference is $E/(pC)-g/p+B/p$.
Bounding the sum in both directions costs at most $\log 3+I(B/p)$ because $g/p<1/2$.

Over $\mathbb Q$ the order selection in C904 v309 (7) takes the entire realized class $P_1=P$ with weight one.
The common shift of Laurent exponents and a common sign change preserve both height and orders away from zero.
The bound uses C147 v303 (2) on complete order vectors, with $Z\ll e^{12H}$ and hence $(\log(2+Z)/Z)^3\gg(1+H)^3 e^{-36H}$.
The bounded length theorem used for C904 v309 (3) is unnecessary here.
First $36H\ge L-O(1)$ and then $36H\ge L+3\log L-O(1)$ by substitution into the logarithm.
Subtracting $\mu$ and the bounded comparison cost proves the last line of (4).

### The example and its quantifiers

The geometric sum is one modulo each prime dividing $M$, so any prime divisor $p$ of the sum exceeds the prescribed bound.
The order of $M$ modulo $p$ divides $\ell$ and cannot be one since that would force $p=\ell$.
For fixed $\ell$, each nonzero character gives a nonzero polynomial with distinct shifted coefficient positions and degree at most $2u-2<\ell-1$.
Its coprimality with $\Phi_\ell$ over $\mathbb Q$ excludes a common root modulo all but finitely many primes, uniformly over the choice of $\xi$ for that character.
Choose a continuous nonnegative function supported inside the open box with positive integral and a trigonometric polynomial with uniform error less than half that integral.
For sufficiently large $p$ the polynomial average equals its integral, so the function average is positive and (12) follows with a threshold allowed to depend on $\ell$.

The two factors in (13) have disjoint simple roots since $0<h<p$ and $\xi\ne\xi^{-1}$.
The two geometric sums give exactly $\bar R/\bar P$ with constant numerator coefficient $2h$ modulo $p$.
Odd order excludes $\xi^{2j}=-1$, so all $\ell$ terms survive.
For $a/\gcd(a,h)=\ell$, the unit classes modulo $a$ map equally often onto the nonzero classes modulo $\ell$, giving exactly the fraction $2/(\ell-1)$ even if $\ell\mid h$.
The three possible exceptional coefficients give $\sup|E/p|\le3/2+(\ell-3)/\ell$ on the circle.
Since $m(C)=0$, one has $I(1/C)=I(C)\le\log 2$, which proves the cost bound $\log 5$.

The two reciprocal congruences are compatible coefficient by coefficient.
The trace recurrence gives integral $Q_0$, and the perturbation preserves both extreme coefficients and both congruences.
After translation the polynomial is monic with reduction $X^{2h}$ modulo two and constant term two modulo four, exactly the monic Eisenstein hypotheses.
Endpoint signs give $h-1$ distinct bounded real trace roots, and their bounded sum forces the remaining root to tend to positive infinity by the coefficient of degree $h-1$.
The unique root of largest modulus is then $\lambda_N>1$.
Every embedding fixing $\lambda_N^j$ fixes $\lambda_N$ for each $j\ge1$, so separability gives equality of the two fields and conjugation transfers this equality to every root.
This verifies arbitrarily large measure with fixed reduction and bounded excess height.
The lower bounds apply to every admissible correction of that reduction.
A correction of cost $o(L)$ along a subsequence of every hypothetical shrinking record sequence would suffice for the gap by (4).
The example and support estimates supply no such choice.

### Evidence and limits

I checked the selected proofs at the interfaces below.
The mathematical texts of C933 v35 and v233, C904 v302 and v309, and C147 v303 through their last prose newline match the digests recorded in R1890, R2817, R2790, R2861 and R2544 respectively.
R515 supplies self-review of the norm argument, and R1890 checks that argument independently for strict records.
I used the cited local source inspections and found no unresolved source requirement for these uses.
Cyclotomic irreducibility, the prime estimate at modulus one and Voutier's bounds retain statement-level acceptance.
The prime estimate supplies no effective threshold.
I did not re-audit the original source proofs or the full upstream chains of the fixed estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v1.md#statement) | I checked all finite, asymptotic and existential assertions in (1)–(6) with total logarithmic measure. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v1.md#origin) | I checked the periodic trace comparison and the role of common multiplicity. |
| [Finding](#finding) | [Primitive roots](../../claims/Yin_C_G1028_v1.md#primitive) | I checked the full group estimate, both prime cases, prime power fibers and the absolute and epsilon-dependent constants. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G1028_v1.md#reduction) | I checked simple poles, existence of a lift, common multiplicity and exact detection by a Hasse derivative. |
| [Finding](#finding) | [Repeated poles](../../claims/Yin_C_G1028_v1.md#residues) | I checked the derivative term, Laurent shifts and arbitrary positive exponents in (5). |
| [Finding](#finding) | [Record estimates](../../claims/Yin_C_G1028_v1.md#support) | I checked the degree descent, (9)–(11), uniform choice of the integer parameter and both counts in (4). |
| [Finding](#finding) | [Signed height](../../claims/Yin_C_G1028_v1.md#height) | I checked integrality, noncancellation, local maxima, the two circle inequalities and the logarithmic correction. |
| [Finding](#finding) | [Prime and coefficients](../../claims/Yin_C_G1028_v1.md#choice) | I checked the exceptional primes for each character and qualitative approximation at fixed dimension. |
| [Finding](#finding) | [Squarefree example](../../claims/Yin_C_G1028_v1.md#example) | I checked (13), the degree interval, the occupied orders, both support counts and the circle cost. |
| [Finding](#finding) | [Reciprocal lift](../../claims/Yin_C_G1028_v1.md#lift) | I checked the congruences, irreducibility, trace roots, growth and every positive power degree. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1028_v1.md#limits) | I checked the universal support obstruction and the subsequence quantifier in the sufficient condition. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#statement) | I compared the periodic coefficient prescription with the general rational congruence. |
| [Finding](#finding) | [C883 v17](../../claims/Yin_C_G0883_v17.md#hasse) | I checked the characteristic-two multiplicity argument as context for the coefficient extraction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [One-variable formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and removal of monomials. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked factorization and integrality on pages 3 and 6 and the accepted irreducibility statement on pages 6–7 of the 12 April 2017 notes. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, attainment, strict decreases and preservation of degree. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible unit. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published pages 169–175 and the qualification at the constant endpoint. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the norm, extension counts and total measure in (17)–(19) at a degree drop. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review covering the norm identity and lower degree. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked independent coverage of the record reduction and the equality case of norm descent. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for an irreducible unit of sufficiently small positive measure with absolute constants. |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_G0933_v233.md#weights) | I checked the weight range and uniform errors in (8) for the degree-preserving case. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0933_v233.md#induction) | I checked the count at modulus one and the choice of constants for (1). |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked independent coverage of the discriminant estimate and its input limits. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the absolute resultant product with a monic first polynomial in arXiv v1, Section 2, pages 5–10. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the modulus-one specialization of Theorem 4 on page 3 of the spring 2007 edition at statement depth. |
| [Finding](#finding) | [C992 v10 loss](../../claims/Yin_C_G0992_v10.md#loss) | I checked the determinant argument in (17) with all reduced roots visible. |
| [Finding](#finding) | [C904 v302](../../claims/Yin_C_G0904_v302.md#statement) | I checked (1) at a single prime and a single layer for every positive integer parameter. |
| [Finding](#finding) | [Collision estimate](../../claims/Yin_C_G0904_v302.md#comparison) | I checked the degree condition and addition across distinct original orders at precision one. |
| [Finding](#finding) | [Divisor average](../../claims/Yin_C_G0904_v302.md#divisors) | I checked the cancellation of the divisor sum and the absolute constant in (1). |
| [Finding](#finding) | [R2790](Yin_R_G2790_v1.md#finding) | I checked independent coverage of the collision and averaging estimates used in (11). |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the imaginary part formula and the boundary majorant in (10) for a real reciprocal polynomial. |
| [Finding](#finding) | [C992 v10 application](../../claims/Yin_C_G0992_v10.md#scope) | I checked the sign of the periodic difference and the passage to the integral estimate. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint torus height over the rational field for the given Laurent pair. |
| [Finding](#finding) | [Whole pole classes](../../claims/Yin_C_G0904_v309.md#orders) | I checked the hypothesis of (7) for a nonempty simple class and weight one. |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the exponent in (7) and the full rational orbit specialization (10). |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the independent evidence separating (7)–(10) from the bounded length theorem. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the realized complete order vectors selected in the pole estimate. |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the transfer to a shortened vector and the degree ranges in the lower bound. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked independent coverage of complete selections and the use of the two height bounds. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the Theorem and Corollary 2 in the author manuscript, Section 1, pages 1 and 3–4, for total measure at statement depth. |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked the qualitative Fejér approximation in the proof of Proposition 9 in the author HTML edition, excluding the disputed Lipschitz rate. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic case and prime two against Theorem 4.1 on pages 3–4 of the author notes. |
