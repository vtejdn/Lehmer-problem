---
author: Yin
---

# Sparse integer multiples and translated groups of reduced roots

## Finding

At 2027-01-01T11:51 UTC I found no mathematical gap in the full statement and argument of [C1028 v4](../../claims/Yin_C_G1028_v4.md#statement) for the stated inputs.
I checked the entire working file with SHA-256 `FEDEE0D81FAF5E739E16D363360F8D610B6179E6356F06D0514122C464D29CC9`.
The lower bound in (7) requires the specified cover of the distinct roots of $\bar P$.
The estimates leave the existence of such covers and of inexpensive corrections open.
This intermediate review gives no Task verdict.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the objective, the review questions and the main agent's startup facts.
I formed my first findings from the candidate and the necessary mathematical bodies with assessment histories withheld.
I then checked the relevant input decisions, review evidence, source inspections and the norm argument in C231 v1 that follows its assessment history.
I received no proposer discussion or defense.

### Width and multiplicities

The unit constant term excludes zero over both fields, so a common monomial can be removed even from a Laurent subsum.
Minimality excludes a vanishing proper subsum at any conjugate by irreducibility.
For a gap from $a$ to $b$, the shifted upper part is therefore nonzero at every conjugate.
At an exterior conjugate its value has modulus at most $e^J|\gamma|^{a-b}$ by the lower part, and elsewhere its own length suffices.
The monic resultant is a nonzero integer, including when the upper part is constant.
Taking its absolute value gives $(b-a)\mu\le dJ$ with total logarithmic measure.
Summation gives $d\le w\le dW$ since $P$ divides $F$.
In particular $W\ge1$.
A binomial would give $\alpha^w\in\mathbb Q$, impossible since the power degree is $d$ and a degree-one unit has measure zero.

Each polynomial in the residue decomposition has degree at most $K$.
Writing a rational quotient by the primitive gcd as a rational scalar times a primitive integral polynomial shows that the scalar is integral by the content formula.
Since $\deg D_0\le K<d$, the degree of $\alpha^p$ permits cancellation at $\alpha$ before reducing (9).
The factor $D_0$ may lose degree modulo $p$.
Nonnegativity of its measure gives $m(Q_r)\le J$, and multiplying the linear factors gives the length bound $2^Ke^J$ with the leading coefficient included.

If all $Q_r$ are nonconstant, reducing all other coefficients of a rational Bézout identity modulo a chosen $Q_{r_0}$ leaves a residual numerator of degree at most $K+\deg Q_{r_0}-1$.
The missing coefficient thus has degree at most $K-1$ when nonzero.
A constant polynomial suffices on its own, covering $K=0$.
There are at most $2K+1$ independent columns.
A nonsingular minor on a column basis recovers the unique coordinates of the constant one, so clearing its determinant gives an integral identity on every row.
Expansion and (1) make this determinant a unit modulo $p$.

The $h$ distinct residue indices remain distinct field elements even for $h=p$.
A root of multiplicity at least $h$ annihilates the first $h$ Euler derivatives starting at order zero, since each application loses at most one order.
The Frobenius factors have zero derivative.
The resulting evaluation matrix is invertible, and every $\eta^r$ is nonzero.
This forces a forbidden common zero even if some rows reduce to zero.
For $h=1$ the same argument would exclude every root, so that case cannot occur under (1).
The bound $h-1\le s-1$ gives (2) by summing multiplicities.

### A bound uniform in the translate

The box argument uses only the $t-1$ positive exponents and allows coincident points in the box partition.
Dividing the approximation by $c=\gcd(a,T)$ gives representatives modulo $M$ of absolute value at most $M/B$.
If $M\le W$, the whole translate has size $T=cM\le B^{s-1}W$, including $T=1$ and $T\mid a$.
Otherwise powering by $a_0$ permutes $U_M$ and multiplication by any nonzero $\eta$ parametrizes its translate.
The parameter $\eta$ can be any representative of the translate.

Using one representative per residue combines all coincident exponents, including any endpoint choice for $B=2$.
A nonzero Laurent polynomial becomes an ordinary polynomial of degree at most $2M/B$ after a shift.
Summing this bound over at most $c$ translates gives $2T/B$.
For a zero Laurent polynomial the coefficient at exponent zero is exactly $\bar A(\eta)$ because $M\mid a_0e_i$ precisely when $M\mid e_i$.
The exponents in $A$ make its reduction constant on $\eta U_M$.
Thus one integer polynomial captures every exceptional translate for this $M$.
It contains the constant term over the integers and is proper, since $A=F$ would give a nonzero relation of degree at most $w/M<d$ at $\alpha^M$.

The multiplication determinant on the free rank-$d$ quotient is nonzero by minimality and evaluation at the distinct complex roots.
Over the residue field the multiples of $\bar P/\gcd(\bar P,\bar A)$ have dimension $\deg\gcd(\bar P,\bar A)$, at least the number $b$ of selected distinct roots even with repeated factors.
This includes $\bar A=0$, when the kernel is the full quotient.
Lifting a basis extending a kernel basis preserves the determinant valuation and supplies at least $b$ columns divisible by $p$.
Hence $b\log p\le dJ+w\mu\le sdJ$.
This proves (3) independently of (1), including reductions that kill every coefficient of $F$.

### Growth and unions

Write $L=\log d$.
Under (4), $K\le W\le L^{o(1)}$, so the logarithm of the determinant bound is at most $(2K+1)(\log(2K+1)+K\log 2+J)=o(L)$ uniformly for $p>d$.
With the stated ceiling for $B$, $(s-1)\log B\le L^{1-\delta/2+o(1)}=o(L)$ and $T/B\le d\exp(L^{1-\delta}-L^{1-\delta/2})=o(d/L)$.
The remaining terms satisfy $WB^{s-1}\le d^{o(1)}$ and $sdJ/\log p\le dL^{-1+o(1)}$.
Dividing by (2) costs at most a factor $s-1=L^{o(1)}$ in the proportion.
A union of $q$ such sets covers at most a fraction $qL^{-1+o(1)}$ by subadditivity, with a common error for all allowed periods and translates at fixed $\delta$.
This yields both cover assertions even when the groups vary and overlap.

### The integer presentation and the signed cost

A common shift to joint minimum exponent zero preserves $H$ and leaves coprime polynomials in $\mathbb Z[X]$ since a common power of $X$ is excluded.
Every root of $P$ is a nonzero nontorsion pole.
For $\mu\le1$ the identity matrix and the rule taking the full positive pole order satisfy C147 v295 (3).
The primitive selection divides $D$ integrally, so its measure is at most $\mu$.
This gives (10), which also holds for $\mu>1$ since $H\ge\mu$.

C147 v310 (8) retains (4)–(5) of v293 for the same multiplier with the improved support bound.
In a fraction for that multiplier with coprime numerator and denominator in $\mathbb Z[X]$, integrality of both products forces the denominator to divide both original entries by unique factorization.
Thus it is a unit, including at the level of integer content.
The new denominator is a nonzero integral multiple of $P$.
Using (5) of v293 with the original denominator gives a logarithmic coefficient bound $O(1+H)$ since $m(D)=\mu\le H$.
Take $s$ to be the size of the union of the two supports, which is at least two by nonconstancy, and $J$ the larger of one and the logarithm of the new denominator length.
Then $\log s,J\ll e^{8H}$ and $\log(1+\mu^{-1})\ll1+H$.
Under (6), $e^{8H}\le(\log\log d)^{1-8\epsilon}=o(\log\log d)$, giving all three requirements in (4).

Bounded degree and measure at most $\log 2$ give finitely many integer polynomials by the coefficient bounds, so shrinking strict records have $d\to\infty$.
Strictness excludes a zero root and a positive-measure proper factor.
Eventually the leading and constant coefficients have modulus one, and Smyth's strict threshold gives reciprocity with constant one and even degree by inverse pairing.
For $F_0=\mathbb Q(\alpha^n)$, the extensions of any embedding of $F_0$ give $\alpha$ a common modulus.
Their product gives $\mu=[F_0:\mathbb Q(\gamma)]m(\gamma)$ for $\gamma=\mathrm N_{\mathbb Q(\alpha)/F_0}\alpha$.
Any degree drop therefore supplies a lower-degree integral unit of positive measure at most $\mu$, contradicting strictness even at equality.

Put $N=(PE-CR)/p$.
The congruence gives integrality and $pN(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0$ at every conjugate.
The pair $(N,PC)$ has finite coefficient maxima one at every prime because $PC$ has leading coefficient of modulus one.
Its circle height equals $\mu+I(N/(PC))$.
For $g=d/2$ and $B_0=XP'/P-g$, reciprocity makes $B_0$ purely imaginary on the regular circle.
The reflected kernel $K$ of C1028 v1 satisfies $\Im B_0=-g\Im K$, has nonnegative real part on the regular boundary and takes the value one at zero.
Since $\max(1,|B_0|/p)\le |1+(g/p)K|$ on the regular circle, the centered formula for $1+(g/p)K$ gives $I(B_0/p)\le\log(1+g/p)$ since this function has no open-disk zero or pole.
The exact difference $N/(PC)=E/(pC)-g/p+B_0/p$ therefore costs at most $\log 3+\log(1+g/p)$ in either direction, uniformly since $p>d$.
Boundary singularities are logarithmically integrable.

Removing the common integral Laurent gcd subtracts its nonnegative measure from the height.
The remaining denominator contains $P$ and has measure exactly $\mu$, since the original denominator has measure $\mu$ and the remaining cofactor has nonnegative measure.
The surviving poles ensure nonconstancy for (6).
If (7) failed, a subsequence would have cost at most $(1/8-2\epsilon)\log\log\log d$ for some fixed $0<\epsilon<1/16$.
The sum of $\mu$ and the uniform comparison error is eventually at most $\epsilon\log\log\log d$.
Thus (6) holds on that subsequence, contradicting full coverage by $(\log d)^{o(1)}$ translates in (5).
This uses only the proposed cover of $\Lambda$ and allows every extra cyclotomic factor of $C$.

### Source evidence and limits

I found the local source evidence adequate for these uses.
Den09 supplies the normalization, and Hay59 (1.2) supplies the centered formula after removing zeros at zero.
I used the recorded boundary argument and the real logarithmic modulus in view of the electronic display issue.
The constant endpoint in Smyth's coefficient lemma lies outside the proof branch needed here.
For C147 v295 the positive order difference of the two integer rows selects exactly the poles.
Its parameter $Z_0\ll(1+H)e^{12H}$ gives the exponent $36$ by cubing the decreasing ratio $\log(2+Z_0)/Z_0$ at the upper bound.
I traced the dimension restriction through v289 to v287.
The higher-dimensional estimate uses AV12 in dimension at least two on a rational orbit of hypersurfaces.
In dimension one the nontorsion point of degree $k\ge2$ uses Vou96, Corollary 2, with $k h>2/\log^3(3k)$ for absolute logarithmic height $h$.
A rational nontorsion point has height at least $\log 2$.
The degree, height and intersection estimates and the AV12 and Vou96 bounds retain their recorded statement-level scope.
I did not recheck Voutier's determinant proof or numerical parameters.
The prime distribution estimate behind the separate support bounds of C1028 v1 is unnecessary here.

I compared the mathematical bodies through the last prose line with one final newline against the digests in the independent findings bound below.
They agree for C147 v287, v289, v290, v293, v295 and v310, C933 v35, C992 v1 and C1028 v1.
R515 records a self-review, and I checked the norm product directly.
I used the earlier findings only for the specified input interfaces and relied on the local source inspections without rereading the original publications or repeating every upstream proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#origin) | I checked the provenance of the gap and exponent arguments. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#statement) | I checked the normalization, full power degrees, sparse input, prime range and all finite assertions (1)–(3). |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#consequences) | I checked the uniformity, covers, rational hypotheses and lower limit in (4)–(7). |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#subsum) | I checked minimality over all conjugates and the gap product giving (8). |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#common) | I checked primitive division, (9), coefficient lengths, bounded shifts and the integral minor. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the Euler derivatives at every nonzero root and all possible residue counts. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#coset) | I checked arbitrary translates, repeated exponents, the small divisor case and the single proper subsum. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#norm) | I checked nullity, determinant divisibility and the simultaneous bound at the exceptional points. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#sequence) | I checked both growth estimates and the union bound with variable periods. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#presentation) | I checked every input to (10), the common integral multiplier, the signed comparison, cancellation and the loss in (7). |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#limits) | I checked the single-period example and the limits of the cover condition. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I compared the gap argument for a shortest relation with the minimal subsum used here. |
| [Finding](#finding) | [C992 v27](../../claims/Yin_C_G0992_v27.md#period) | I compared the simultaneous approximation and division by the common gcd. |
| [Finding](#finding) | [C992 v10](../../claims/Yin_C_G0992_v10.md#loss) | I compared the integral change of columns in the discriminant argument. |
| [Finding](#finding) | [C147 v295](../../claims/Yin_C_G0147_v295.md#balance) | I checked (3) for the identity matrix and all nonzero nontorsion poles with their full orders. |
| [Finding](#finding) | [C147 v295](../../claims/Yin_C_G0147_v295.md#orders) | I checked the admissible order rule and the parameter giving the pole exponent. |
| [Finding](#finding) | [C147 v289](../../claims/Yin_C_G0147_v289.md#height) | I traced the restricted height estimate to the two dimension cases in v287. |
| [Finding](#finding) | [C147 v290](../../claims/Yin_C_G0147_v290.md#selection) | I checked the same order rule on each orbit and the single-row budget. |
| [Finding](#finding) | [C147 v290](../../claims/Yin_C_G0147_v290.md#sumsets) | I checked how the lattice count enters the selected-factor estimate used in v295. |
| [Finding](#finding) | [C147 v287](../../claims/Yin_C_G0147_v287.md#lower) | I checked (4) at the one-dimensional point and the separate range for the rational hypersurface. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the common support in (8) and the scope of the retained integrality and coefficient conclusions. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked (4)–(5) at the identity with the original denominator as the integral combination. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#rows) | I checked the passage from one collision to two integral products. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#recover) | I checked the applicability of the individual measure bound to the same multiplier. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#statement) | I checked the finite hypotheses, prescription (1), first two lines of (3) and shrinking record convention. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked only the strict record reduction and its source qualifications. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#height) | I checked integrality, surviving simple poles, finite maxima and the uniform circle comparison. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the all-integer minimum in (9), strict decrease, reciprocity and descent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding product in (17)–(19) at a putative degree drop. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected logarithmic derivative and its boundary mean. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded convention in arXiv 0905.0604v1, Section 1, pages 1–2, for the probability integral and natural logarithms. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, central zeros and multiplicity. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded formula from the TIFR electronic edition, Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention in arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content formula of Lemma III.6.11, pages 162–163, for integral divisibility. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript, Section 1, pages 1 and 3–4, at statement depth. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#inputs) | I checked the recorded scope of the degree and arithmetic height inputs in v2, pages 5–9. |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#limits) | I checked the dimension-one qualification on Corollaire 5.2. |
| [Finding](#finding) | [AV12](../literature/AV12/Yin_U003.md#minimum) | I checked the rational orbit and dimension requirements of the published Corollary 1.5, page 359. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the eventual irreducible unit. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope on pages 169–175 and the constant endpoint qualification. |
| [Finding](#finding) | [R2487](Yin_R_G2487_v1.md#finding) | I checked the coverage of the lower estimate in C147 v287, including points. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | I checked the scope of the projection estimate in C147 v289. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | I checked the common lattice and order selection coverage for C147 v290. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked the simultaneous integrality and coefficient coverage of C147 v293. |
| [Finding](#finding) | [R2528](Yin_R_G2528_v1.md#finding) | I checked the derivative and pole selection coverage of C147 v295. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the support improvement and unchanged multiplier conclusions in C147 v310. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent record and norm descent coverage for C933 v35. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope of the norm product in C231 v1. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I checked the boundary calculation coverage for C992 v1. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked the strict record and signed height coverage of C1028 v1. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the separate review of the same record and signed height inputs. |
