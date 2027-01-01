---
author: Yin
---

# Independent review of sharp generic recovery from cyclic resultants in C910 v20

## Finding

I found no mathematical gap in the full [statement and proof](../../claims/Yin_C_G0910_v20.md#statement) for either coefficient space.
The sharp lengths concern initial segments of signed resultants and uniqueness among all competitors in the same space and degree.
Both examples disprove the corresponding pointwise assertions even under the indicated distinctness and nontorsion conditions.
The application gives a conditional integrality test and leaves the uniform Mahler measure question open.

I reviewed the working file for Sheng Yin at 2027-01-01T20:20 UTC as an isolated Codex reviewer in a fresh context with no role in proof development.
This finding covers the complete file with SHA-256 `3D49608EE2E0290EF909EBFFE51B3438D56DBE16BB0BCF46692009CE0C586A4B`.
I received the fixed input and review questions without development discussion, author defenses or prior verdicts.
I formed my initial findings from the candidate, the mathematical inputs preceding their assessment histories and the relevant original source passages.
I then checked the selected decisions and review evidence for C910 v18 and v19, the cited source records and the general determinant proof following the history in C230 v1.
I checked the arguments used here directly.
This finding makes no Claim adoption or Task decision.

### Signed data and coefficient spaces

Reversing the $nD$ root differences multiplies the product by $(-1)^{nD}$, including for repeated roots.
The primitive factors therefore follow by dividing by the known proper-divisor factors, which are nonzero throughout a nonzero prefix.
Conversely their products with the same signs reproduce that prefix, so the two sets of data define identical fibers and generate the same field.
The formula in the general space allows roots at zero.

For degree $2s$ the largest terms of $X^s(X+X^{-1})^i$ have coefficient one and degrees $s+i$.
Descending through the top half gives an integral triangular inverse, and reciprocity determines the remaining coefficients.
This argument includes repeated roots at the fixed points of inversion.
The equation $X^2-yX+1=0$ identifies exactly one inverse pair for each trace $y$.
The singleton nodes are $(u,v)=(1,-1)$ or $(2,-2)$ according to the space.
At $-1$ the reciprocal evaluation contributes the factor $(-1)^s$, and at every order above two the powers of paired primitive roots cancel.
Each group thus has total degree $e_j\#S_j=\varphi(j)$.
Galois automorphisms preserve exact order and inversion, so the coefficients of the observation polynomials are fixed in a finite cyclotomic splitting field.
The nodes are algebraic integers, making these rational coefficients integers.

### Rank and the generic number of points

For the polynomial ring $S$ over the algebraic numbers the kernel of reduction from $S/(I_0,UV)$ to $S/(I_0,U)$ consists precisely of classes $Uq$.
Changing $q$ by an element of $(I_0,V)$ leaves this class unchanged.
The resulting dimension inequality needs only surjectivity onto that kernel.
Splitting all products counts repeated factors separately and ends in $M$ quotients of dimension one because the selected evaluations at $s$ distinct nodes form a Vandermonde system.
Extension of scalars preserves the graded dimensions.
The homogeneous representatives therefore number at most $M$, and subtraction of matching homogeneous multiples of $B_j-a_j$ lowers the remaining coefficient degree over $A$.

The independent substitutions $a_j=w_j^{e_j}$ preserve distinct monomials.
For each node choice exactly one factor in each unsquared product vanishes at the chosen constant polynomial.
The differential is a Vandermonde row times a nonzero scalar, so each positive homogeneous degree of the formal solution is determined and solvable.
Its constant term identifies all nodes by disjointness and the right sides identify all signs, with only the positive choice for $e_j=1$.
Products of affine separators interpolate on any finite set of distinct points.
Thus the $M$ evaluations are independent over the series fraction field and force the spanning set to be a basis there.
Any nonzero relation over $A$ would survive the injection into this field.
This proves freeness and preservation of rank under every specialization, including fibers with multiplicity.
The evaluation image is finite dimensional over the data field, proving algebraicity over that field.

A pair of different formal solutions excludes only finitely many rational parameters in the proposed linear form.
A separating choice diagonalizes the dual multiplication action with distinct eigenvalues, giving a nonzero discriminant.
Over the algebraically closed field $K$ each simple eigenline in a specialized fiber is stable under every multiplication operator.
Its scalar actions preserve sums, products and the unit, and the distinct eigenvalues distinguish the resulting $M$ points.
The dimension bound limits every fiber to at most $M$ distinct points.
Freeness makes $A$ inject into the algebra, which becomes $\mathbb Q[c]$ on eliminating the parameters.
Hence the discriminant remains a nonzero polynomial on coefficient space.
Multiplying by the finitely many nonzero observation polynomials still gives a nonempty principal open set in every allowed $K$.
For the first $s$ groups this gives exactly $\prod_{j=1}^s\varphi(j)$ distinct solutions there, including the input.

### Separation and the sharp length

For $s\ge2$ omitting group two leaves $s$ groups and keeps the parameter $T$ at $u$.
The root $t=u-T/H(u)$ is transcendental over the node field and the other roots specify the chosen nodes.
The differential with the row at $u$ is again invertible.
This supplies all $M$ independent evaluations for this choice of groups.
Equality of the readings at $v$ as series forces equality of the zeros $(u-v)H(u)$ of the constant observations as polynomials in $T$.
Since $H(v)\ne0$ and $u\ne v$, the two expressions now have a common variable $t$.

The first variation in $w_j$ vanishes at $u$ and at every other chosen node.
Its value at $t_j$ is the sign divided by the product of the other evaluations in group $j$.
Interpolation gives exactly (5), with $\ell_j(v)\ne0$ since its $s-1$ prescribed zeros exhaust its degree.
The nonzero constant numerator leaves a simple pole at every unchosen node of that group and no other finite pole.
The complement identifies $t_j$, including the forced choice for a singleton.
Once all nodes agree each nonzero variation fixes its sign.
Thus multiplication by $F(v)$ itself has distinct eigenvalues over the extension, proving (4).

The same injective pullback of the discriminant gives a nonempty open set on which all the required readings are nonzero and the observed root is simple.
Clearing the divisor-recursion denominators in (6) and multiplying by the product of the readings gives a polynomial nonvanishing test.
For data arising from a polynomial, its evaluation row is a left eigenvector taking value one on the unit.
Simplicity at the observed value makes the normalized linear system uniquely solvable over the field of the readings even if other eigenvalues repeat.
Evaluating the reduced coordinates recovers every coefficient over this field.
Every competitor with the same data supplies that same row, without a regularity assumption on the competitor.
The test is sufficient and a zero derivative alone leaves the number of points undecided.

For $s\ge3$ the factor $\varphi(3)=2$ already forces generic ambiguity at length $s$ and hence at every shorter prefix.
Two nonempty principal opens intersect since their defining polynomials have nonzero product over an infinite field.
For $s=2$ the two singleton values determine the two free coefficients on the nonzero locus and one evaluation leaves an affine line.
For $s=1$ the first signed reading gives the sole coefficient by an affine formula, and the empty prefix gives no constraint.
These cases also give polynomial tests directly for the longer prefixes.

### Quartic arithmetic

I recomputed the resultants in both examples as determinants of multiplication by the displayed polynomial modulo $X^n-1$, using $\tau^2=-1/2$ in the quartic.
Both degrees are even, so these determinants have the requested signs.
For $u=\pm\tau$ the unperturbed quartic is $(X^2+1)(X^2+X+1)$.
The first two primitive products are $6,2$, and the next two are $3u^2=-3/2$ and $4u^2=-2$.
Squaring permutes the fifth roots and the factor at one is one for $(1+u)X^2-u$.
The product $(1+u)^5-u^5$ reduces to $1-5+5/4=-11/4$.
Modulo $X^2-X+1$ the quartic is $(2+u)X-2-2u$, giving primitive product $4+6u+3u^2$.
I obtain $(6,12,-9,-24,-33/2,-45-108u)$ through order six.
The distinct constant terms $1-\tau$ and $1+\tau$ both exclude reciprocity.
On the circle the unperturbed part divided by $X^2$ is real and the perturbation has imaginary part $\operatorname{Im}(u)(1-\cos(2\theta))$.
Its only possible zeros occur at $1,-1$, where the polynomial is nonzero.

Trial division by $2,3,5,7,11,13$ excludes all prime divisors up to $\sqrt{233}$, and $2\cdot62^2+1=33\cdot233$.
Multiplication of the reduced linear factors for $43,55,141,226$ gives coefficients $(172,1,64,1,1)$ in ascending order.
Starting from one and appending the previous list times each successive root, I obtain
\[
  1,43,55,35,141,5,66,42,226,165,81,221,178,198,4,172.
\]
There are sixteen different residues.
The elementary symmetric functions of the subset products are integral symmetric polynomials in the original roots, so the subset polynomial and its discriminant specialize under this reduction.
The nonzero reduced discriminant proves distinctness in characteristic zero and conjugation gives the other sign.

### Reciprocal arithmetic

The trace cubics are $Y^3-15Y^2-17Y-4$ and $Y^3-17Y^2-17Y+4$.
The sextics have ascending coefficients $(1,-15,-14,-34,-14,-15,1)$ and $(1,-17,-14,-30,-14,-17,1)$.
Both trace values at $2,-2$ are respectively $-90,-38$, giving primitive factors $-90,38$.
At $-1,0$ the two signs give opposite values of magnitudes three and four, hence factors $9,16$.
I obtain $(-90,-3420,-810,-54720)$ for both prefixes.

The plus cubic has values $-3,5/8,-4$ at $-1,-1/2,0$.
The minus cubic has values $-38,3,4,-29$ at $-2,-1,0,1$.
At four the values are $-248,-272$ and both leading signs are positive.
The two indicated inner intervals and the interval above four exhaust each cubic's roots and exclude every integral divisor of four.
Each cubic is irreducible over $\mathbb Q$ and defines a totally real field.
The exterior trace has two conjugates strictly between $-2$ and $2$, so its quadratic discriminant cannot be a square in that field.
Adjoining an exterior root doubles the degree to six since the trace is recovered by adding its inverse.
This proves irreducibility of each sextic.

In a splitting field an automorphism can send any selected representative to the unique root of modulus greater than one.
It carries its inverse to the interior root and the other pairs to the unit circle.
Taking moduli in a torsion relation therefore forces the selected exponent to vanish, separately for all three choices.
This proves independence modulo torsion, excludes all torsion roots and distinguishes the $27$ signed products.

### Integrality application

The rational initial readings under (6) first give rational coefficients.
In [C910 v18, (1)](../../claims/Yin_C_G0910_v18.md#statement) take $P=f$, $d=2s$, $g=h=s$ and zero prescribed integral coefficients.
The threshold depends on the fixed positive measure ceiling, which may be enlarged to a positive constant if necessary.
The total measure uses natural logarithms and includes the leading term $\log|1|=0$ here.
The original absolute discriminant is at least one, and nontorsion makes every division legitimate.
Factoring $x^{2j}-1$ at every root gives exactly $r_{2j}/r_j=B_j(P)$ in the notation of v18.
These additional tests can use readings through $2s$.

I rechecked the full-prefix argument of v18 at this specialization.
The normalized derivative determinant contributes $|\operatorname{disc}P|^{1/2}|P(z)|^k$ at a circle maximum, with $k=\lceil\sqrt d\rceil$.
The row bounds give $A=\log\max_{|z|=1}|P(z)|=O_M(\sqrt d\log d)$.
For a denominator prime $p$, reduction of the primitive multiple leaves at most $d-2$ nonzero roots counted with multiplicity.
At each tested prime $q\in(s/3,s]$ other than $p$ the valuation of the primitive factor is at least $q-1-A/\log 2>0$ for large $d$.
A common root with the reduced cyclotomic factor has order $2q$ for odd $p$ and $q$ at two.
The binomial bounds give $\gg s/\log s$ available primes.
If $\log p\le d^{2/3}$, the product of $p^i-1$ through $\lceil d^{1/40}\rceil$ accounts for only $O(d^{43/60}/\log d)$ such primes of small order.
The remaining distinct factors of degrees greater than $d^{1/40}$ exceed the degree budget.
Thus $p>2s$ and odd-divisor inversion has error at most $nA(1+\log n)/\log p=o(\varphi(2n))$ uniformly for $1\le n\le s$.
All $s$ orders are then required, each consuming two roots by inversion or even multiplicity at $-1$, a contradiction.
Integral coefficients give integral products directly by monic division.
The application imposes no claim that small measure forces (6).

### Source scope and prior evidence

I checked [HL04 arXiv v4](../literature/HL04/readme.md#recovery) directly at (1.1) on p. 1, Theorem 1.1 and Conjectures 1.2 and 1.3 on p. 2, the proof on pp. 9–10 and Section 5 on p. 11.
The printed sentence before Conjecture 1.2 has $f(1/x)=x^d f(x)$, impossible for a monic polynomial of positive degree by the extreme powers.
I read the reciprocal question with $x^d f(1/x)=f(x)$ as specified in v20 and consistent with the inverse pairs on p. 9.
Conjecture 1.2 prints no genericity restriction, so the sextic pair refutes that universal reading under this convention.
Conjecture 1.3 says “generic” and v20 proves its length on a nonempty Zariski open set in every positive degree.
The proof of Theorem 1.1 excludes torsion and requires distinct subset products on p. 9 or distinct quotients for disjoint pairs of subsets on p. 10.
The latter pairs correspond bijectively to exponent vectors in $\{-1,0,1\}^s$.
Nontorsion itself cannot hold throughout any nonempty coefficient open set, since tuples of roots of unity are Zariski dense by successive univariate interpolation, and the root and inverse-pair parametrizations are dominant.
The two collisions show why these explicit conditions alone cannot guarantee the shorter lengths.
The quartic inversion mentioned on p. 11 is compatible with generic inversion.
The examples leave the longer bounds $2^{d+1}$ and $2\cdot3^{d/2}$ in Theorem 1.1 untouched.
I infer no further authorial choice of meaning for Conjecture 1.3.

[Gra26, hexagon v1, Theorem 1, p. 1](../literature/Gra26/readme.md#recovery) matches the open-set reciprocal conclusion for every $g=s\ge1$ against arbitrary monic reciprocal competitors of degree $2g$.
I checked this attribution only and used neither its proof nor its formalization.
I accept the cyclotomic factorization and integrality from Bel17, author notes of 12 April 2017, pp. 3 and 6–7, and the fixed-field, conjugacy and symmetry statements in Mil22, Theorem 3.10, Remark 3.14 and Theorem 5.36, pp. 44–46 and 99–100.
I checked the cited passages and their hypotheses, including the coefficient ring $\mathbb Z$ for symmetry, without a full source proof audit.
I found no outstanding source issue affecting the argument.

The selected v18 and v19 decisions concern the positive binomial products.
Their mathematical texts before the histories, with one final LF, match the input hashes in [R3422](Yin_R_G3422_v1.md#finding) and [R3427](Yin_R_G3427_v1.md#finding) for v18 and [R3428](Yin_R_G3428_v1.md#finding) and [R3434](Yin_R_G3434_v1.md#finding) for v19.
I compared the former findings at the complete prefix and the latter at the trace, algebra and separation steps.
In v20 the reserved observation is linear in $F(v)$ and the new argument covers every choice of $s$ groups for freeness.
The v19 method supplies context for these directly checked changes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0910_v20.md#origin) | I checked the stated relation to the two reconstruction questions and the earlier construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v20.md#statement) | I checked both coefficient spaces, the data field, every positive degree and the unrestricted competitors within each space. |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G0910_v20.md#groups) | I checked the resultant sign, divisor inversion, trace coordinates, disjointness and integral observation polynomials. |
| [Finding](#finding) | [Finite algebra](../../claims/Yin_C_G0910_v20.md#algebra) | I checked the spanning bound, independent formal evaluations, freeness for every index set, specialization and the exact generic count. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0910_v20.md#separation) | I checked the common parameter, poles, signs, discriminant pullback, polynomial test and rational recovery at a simple observed root. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0910_v20.md#exceptions) | I recomputed the six readings and all reduced products and checked the torsion exclusion and specialization. |
| [Finding](#finding) | [Sextic](../../claims/Yin_C_G0910_v20.md#reciprocal) | I checked the four readings, root intervals, degree doubling and independence modulo torsion for each polynomial. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0910_v20.md#application) | I checked the rationality step, full list of hypotheses and the extra product indices in the integrality criterion. |
| [Finding](#finding) | [HL04](../literature/HL04/readme.md#recovery) | I compared the signed convention, printed conjectures, both explicit genericity conditions and quartic discussion with arXiv v4. |
| [Finding](#finding) | [Gra26](../literature/Gra26/readme.md#recovery) | I checked the reciprocal attribution against Theorem 1 of hexagon v1, including the quantifier over competitors. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive roots, degrees, order factorization and integrality in the cited author notes. |
| [Finding](#finding) | [Mil22 on splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked fixed coefficients and transitivity on the roots of each irreducible sextic over the rationals. |
| [Finding](#finding) | [Mil22 on symmetry](../literature/Mil22/readme.md#symmetric) | I checked the integral polynomial identity that permits reduction of the subset discriminant. |
| [Finding](#finding) | [C910 v19 notation](../../claims/Yin_C_G0910_v19.md#statement) | I compared the positive products and squared observation with the data used here. |
| [Finding](#finding) | [C910 v19 traces](../../claims/Yin_C_G0910_v19.md#products) | I checked the triangular trace calculation and its extension to the orders used here. |
| [Finding](#finding) | [C910 v19 algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I compared the homogeneous quotient and formal lifting argument with the arbitrary groups in v20. |
| [Finding](#finding) | [C910 v19 separation](../../claims/Yin_C_G0910_v19.md#separation) | I checked the change from the squared singleton to the unsquared value at the reserved node. |
| [Finding](#finding) | [C910 v18 criterion](../../claims/Yin_C_G0910_v18.md#statement) | I checked the measure, reciprocal degree, discriminant, torsion, rationality and threshold hypotheses for (1). |
| [Finding](#finding) | [C910 v18 circle bound](../../claims/Yin_C_G0910_v18.md#circle) | I checked the normalized determinant estimate and the resulting uniform valuation bound. |
| [Finding](#finding) | [C910 v18 reduction](../../claims/Yin_C_G0910_v18.md#orders) | I checked the primitive factorization and root count at a denominator prime. |
| [Finding](#finding) | [C910 v18 prime tests](../../claims/Yin_C_G0910_v18.md#small) | I checked exclusion of smaller primes for the full prefix, including characteristic two. |
| [Finding](#finding) | [C910 v18 inversion](../../claims/Yin_C_G0910_v18.md#prefix) | I checked the uniform inversion error and the contradiction with the available degree. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked cancellation of the within-group factors for the normalized derivatives in v18. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | I compared the row estimates with the explicit discriminant hypothesis of v18. |
| [Finding](#finding) | [C1036 v3](../../claims/Yin_C_G1036_v3.md#primes) | I checked the two binomial estimates used to supply primes for the prefix argument. |
| [Finding](#finding) | [C899 v1](../../claims/Yin_C_G0899_v1.md#orders) | I checked the product bound for the excluded primes with one fixed denominator prime. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm conventions retained in v18. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient included. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded Jensen convention at unit-circle zeros in the normalization of v18. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention for the original monic polynomial in v18. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the recorded resultant convention and leading factor for the primitive multiple in v18. |
| [Finding](#finding) | [R3422](Yin_R_G3422_v1.md#finding) | I compared the checked input and the supporting estimates for the full prefix in v18. |
| [Finding](#finding) | [R3427](Yin_R_G3427_v1.md#finding) | I compared the checked input and the degree and valuation bounds for (1) of v18. |
| [Finding](#finding) | [R3428](Yin_R_G3428_v1.md#finding) | I compared the checked input and the algebra and separation findings for v19. |
| [Finding](#finding) | [R3434](Yin_R_G3434_v1.md#finding) | I compared the checked input, the field qualification and the simple-root recovery in v19. |
