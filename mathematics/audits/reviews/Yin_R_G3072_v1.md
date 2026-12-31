---
author: Yin
---

# Independent review of integral equations and simultaneous cancellation on modular curves of prime level

## Finding

At 2026-12-31T07:49 UTC I independently reviewed the entire working candidate [C1013 v1](../../claims/Yin_C_G1013_v1.md#statement) for Sheng Yin.
The SHA-256 of the file was `2913D2999E6AB3EBD9BCDF5F4DB84C840AFFFC1CE43D896AF2C5525BC5C4C97C`.
I was a separate Codex reviewer in a fresh context and took no part in developing the proof.
The assignment supplied the scope, startup facts and adoption labels for earlier work.
I formed my initial findings from the candidate, the cited mathematical arguments, the contract passages and the relevant source statements before consulting prior decision records, source audits or R2437.
I saw no proposer discussion, defense or earlier review of this candidate.

**I find the full intermediate argument valid at the stated scope.**
The character choice forces a large contribution on a fixed arc.
The simultaneous choices suppress the contribution above the height threshold and satisfy the uniform width bounds.
There is no estimate here forcing the complementary contribution to tend to zero.
This finding gives no Task verdict.

### Markings, local coordinates and divisors

Pairing inverses gives the asserted square root of $-1$ since $n$ is even.
Multiplication by either root has order two modulo sign and no fixed nonzero class.
For the marking $\tau/p$, lattice scaling sends the transformed point to $(a\tau+b)/p$.
Two matrices give the same coset exactly when their first rows agree up to sign modulo $p$, and elementary column operations lift every nonzero row.
The substitution $\tau\mapsto-1/\tau$ changes the marking to $-1/p$ after scaling, as required for the other convention.

The right translation orbits have lengths $p$ for $a\ne0$ and one for $a=0$.
There are $n$ of each, accounting for $n(p+1)=(p^2-1)/2$ effective cosets.
The parameters use those exact periods after conjugating to infinity.
The closed region has consistent height on identified sides, and its bounded truncations are compact.
Above height one, translating the real part reaches the standard strip and changing the row by translation preserves the height.
This covers the high region in all copies.
The fiber count below takes place on the compact quotient itself, including points over elliptic values.

On compact patches of the upper half-plane the lattice norm is uniformly comparable to the integer coordinate norm.
The shifted cubic series therefore converges normally there, since no relevant multiple of the marking hits the lattice.
Oddness gives zeros at all three nonzero half periods, which exhaust the degree of the triple pole.
The scale factors cancel, and the ratios are nonzero off the cusps.
Shifting the theta factors gives $\Theta_q(q^2v^2)=q^{-1}v^{-4}\Theta_q(v^2)$, hence periodicity of $D_q$, and inversion gives oddness in the additive variable.
Its divisor agrees with that of $\wp'$, so their quotient is constant in the point.

For $1\le u\le n$ the residual exponents for both $u$ and $2u$ are positive.
Thus (7) has integral unit factors even after inversion, with the two signs supplied by the residue representatives.
The order pairs are opposite under multiplication by $k$, and every $A_a$ is nonzero.
At width one the limiting arguments avoid both $1$ and $-1$.
These checks give the stated divisors, the rational expansion at infinity and $D_f=\sum_{a\in T}|A_a|\le p^2$.

### Covering degree, integrality and measure

In a local coordinate with base parameter $v^j$, cycling the $j$ branches removes fractional exponents from the symmetric functions.
Finite pole orders give meromorphic extension, including at infinity, and the regular local product specializes with multiplicity $j$.
Riemann–Roch applies to both divisors since their smaller degree is greater than $2g_0-2$.
The dimension difference $D_h$ makes evaluation onto the whole regular fiber surjective.
A separating function then has degree at least $D_h$ over the base by distinct values on nearby fibers.
Interpolation has symmetric coefficients after clearing a power of its nonzero discriminant, so the same local argument makes them rational on the sphere.
This proves the field degree equality used for both $f$ and the monomial projections.

For a zero of $f$ of order $j$, the leading terms of $X^m t^i$ with $m\ge0$ and $0\le i<j$ have coefficients $\pm1$ and degrees $jm+i$ exhausting the nonnegative integers exactly once.
Successive subtraction gives a free basis over $\mathbb Z[[X]]$ without dividing by $j$.
Inverting $X$ permits every finite negative power of $t$.
The $j$ inverse expansions have distinct leading coefficients, so evaluation diagonalizes multiplication by $g$ via an invertible Vandermonde matrix even when eigenvalues coincide.
The local characteristic polynomials give integral Laurent expansions at zero for the full product, whose coefficients have poles only at zero and infinity.
Repeating for $g^{-1}$ makes the constant coefficient a Laurent unit.

Each irreducible factor over $\mathbb C(X)$ vanishes upon substitution on infinitely many fibers, hence identically.
The field tower gives $Q=F^e$ and generic repetition exactly $e$ by separability.
Successive monic coefficients recover rational Laurent coefficients of $F$.
Clearing the highest power of any prime occurring in the denominators would produce a nonzero reduction with zero $e$-th power in a domain.
This proves integrality, and the constant coefficient of $F$ is itself a unit.
Monic division and localization give the substitution kernel, uniqueness and absolute irreducibility.

The constant term excludes zero roots above the unit circle.
Jensen with boundary roots, logarithmic integrability and monicity give the integrated positive part with factor $1/e$.
Local inverse branches make the restricted sums measurable off the finite set of critical values, and the prescribed sums at those values preserve measurability.
Changing the marking by $k$ sends each ratio to its negative reciprocal and preserves the phase probability under $x\mapsto-1/x$.
The two integrated parts agree, giving $1/(2e)$ in (3).
As a check, the constant term also forces the sum of the signed logarithms on each such fiber to be zero.
The Laurent involution preserves the kernel, so negation translates the exponent set and the polygon is centrally symmetric.

### Directions, edges and positivity

The four residues per column of the extension in (8) give $\|\gamma\|_2=2\|x\|_2$ and $\|-2B\|_2=4\|Mx\|_2$ on the full residue set.
The transform has norm $2\sqrt p\|x\|_2$ and zero constant mode.
The second difference gives negative nonconstant Fourier coefficients of $d$ with absolute sum $\widehat d(0)$.
Evenness makes the two terms for $j=\pm1$ coincide, each with coefficient of magnitude $1/(4p\sin^2(\pi/(2p)))\ge p/\pi^2$.
Subtracting the norm bound for all others leaves a multiplier at least $(4/\pi^2-1/4)p$, and the upper multiplier is at most $p/4$.
This proves (9) with absolute constants for every transversal.

For $c\ne0$ and $c_1=0$, invertibility makes $A,B$ independent.
The coordinate change has determinant $-1$, and the $V$ exponent is the original dot product with $u$.
The order of $Z$ is $\det(u,w_a)$, giving one absolute contribution per pair.
Localization is valid since $Z$ is nonconstant, and the shifted equation is coprime to $V$.
Its degree is therefore $D_h/e$.
Homogeneity and continuity extend the width identity in (4) to every real direction.
For the difference body, the support function of each segment in (10) is $|\det(u,w_a)|/e$.
Central symmetry divides the resulting face lengths by two for the original polygon.
Only the segments with $w_a$ parallel to the exposing normal contribute length, giving the partial widths and one opposite pair of edges per line.
Summing both lengths gives the factor two in the perimeter.

There are $2L$ vertices, and an integral direction of positive width admits an extremal boundary path of at most $L$ edges.
Absolute irreducibility and dimension two exclude any factor in a single primitive character.
Thus C954 (15) gives (11) with the stated constant.
I checked the underlying comparison through the resultant, the density bound $4M$, the radial estimate leaving $MS/4\ge1/4$ and the substitution with $R=W_u/(u\cdot e_{\rm edge})$.
The mathematical body of C954 through its last sentence with one final newline has the final hash recorded by R2437.
Its selected decision and that finding cover (15) and the integral hypothesis of (16).

In the inward coordinates, removing monomials leaves a nonzero edge constant term.
For each nonzero root the strict perturbation on successive small circles preserves a positive disk count even for a repeated root.
The torus zeros lift by (2), and compactness supplies a limit with $V=0$ and $U$ finite and nonzero.
Only a width $p$ cusp can occur, where order zero forces $U$ to equal a sign.
Equal endpoint moduli propagate from the monic top vertex.
For $c=0$ the equation is $Y-1$ and $e=D_f$.

### Character and fixed arc

For $p\equiv5\bmod8$, the square test gives $\chi(k)=-1$.
Pairing the two halves and permuting the absolute residues gives $\widetilde B_a=-\chi(a)C_p$.
The two sign vectors each have norm $\sqrt N$, so (9) gives $|C_p|\asymp p^{3/2}$.
The shear by $f$ preserves the field, line count and logarithms of moduli on the circle.

Two distinct indices of positive order $v$ would be the two roots of $2a^2+2av+v^2$ modulo $p$.
Their sum would be $-v$ modulo $p$, impossible for a positive sum at most $p-1-2v$.
The consecutive residues from $(k-1)^{-1}$ cannot be opposite, so a simple zero occurs.
The absolute slopes are distinct among the positive orders.
For each fixed $p$ the resulting distinct powers of $|X|$ separate the value on the simple branch from all others in a sufficiently small generic fiber, forcing $e=1$.
At $p=5$ there is just one pair, $c=0$ and $D_f=1$, consistent with this conclusion.

Two residues in one interval give a nonzero vector $(r,s)$ of length $O(\sqrt p)$.
Its orthogonal partner $(s,-r)$ satisfies the same congruence since $ks\equiv k^2r\equiv-r$.
Rounding costs $O(\sqrt p)$ uniformly in the target multiplier, so one fixed multiplier realizes the tolerance with both coordinates positive and below $p/2$ for large $p$.
On a fixed closed disk inside the left half-plane the arguments stay in a compact subannulus of the punctured unit disk and $q$ tends uniformly to zero.
For $x=2-\sqrt3$, the identities $1+x^2=4x$ and $(1-x)^2=2x$ give the value $-1$.
The absolute quotient $x(1+x^2)/(1-x)^4$ has positive derivative there, and the exponential coordinate has nonzero derivative.
The strict boundary margin survives both the fixed arc perturbation and the uniform approximation.
Rouché gives at least one lift per phase, with $-\log|t|\asymp p^{-1/2}$ and height $\gg\sqrt p$.
The two residue lists in (13) each partition the exponents prime to $p$, and summing the nonnegative majorants costs $O(\sqrt p)$.
The order term has magnitude $\gg p$, giving (5) on an arc of fixed positive Haar measure.

### Simultaneous estimates and scope

At width one the limiting logarithms differ by at least $2\pi/p$ by the derivative bound.
The uniform $O(|q|)$ error is smaller, including the limit at the cusp.
At width $p$ the smallest possible residual exponent is $\min(u,p-2u)$, with subsequent terms in each progression spaced by $p$.
This gives both bounds of (14) uniformly in phase.
A crossing requires $|b-a|\ll h\log p$ and at least one endpoint distance below $3h\log p$, since $p^{-6\pi}=o(1/h)$.
For each sign the squared distance between distinct pairs is a positive multiple of $p$.
Packing separately in the enlarged squares proves (15) with every translation covered.

Each row deletes $O(J_0)$ coordinates by the paired permutation, giving the exponent $1/5+2/3=13/15$ in the loss.
There are at most $(Cp^3)^{|\mathcal A|}$ classes of integer orders for an absolute $C$.
Subtracting the same representative preserves distinctness and at most $p$ possibilities per coordinate.
The subtraction cancels the orders exactly, and all positive exponents in the residual unit series exceed $J_0$.
The sum of absolute exponents is $O(p^2)$ and $J_0/h\ge p^{1/15}$.
Multiplying the uniform bound by at most $D_f/(2e)$ gives the second estimate of (6).

A fixed slope at $r$ specified indices imposes $r$ independent equations by invertibility of $M$.
Solving in the full space leaves at most $p^{N-r}$ possibilities in the translated box.
The union over $O(p^4)$ slopes and row subsets costs at most $p^{N-r/2}$, negligible in (17).
For the second exclusion, unit cubes with disjoint interiors map to volume at least $(b_0p^{3/2})^N$ each with $\ell^1$ displacement $O(p^{5/2})$.
The ball volume and $N!\ge(N/\exp(1))^N$ give at most $(C_2\delta p)^N$ lists per integer center.
Even the union over $O(p^{3/2})$ centers is negligible since $p^{13/15}\log^3 p=o(p)$.

Rounding changes the distance by $O(p^2)$, negligible against $\delta p^{7/2}$ in the bounded range where $\|B-\lambda A\|_2=O(p^3)$.
For $|\lambda|\ge C_1p^{3/2}$ the term $|\lambda|\|A\|_1$ dominates since $\|A\|_1\asymp p^2$ and $\|B\|_1=O(p^{7/2})$.
This gives (18) for all real $\lambda$ and forces $\|c\|_2\asymp p^{3/2}$ by (9) and the entry bounds.
For $u_1=0$ the determinant vector is a multiple of $A$.
Otherwise (18) applies with $\lambda=u_2/u_1$.
Cauchy–Schwarz on fewer than $r$ indices gives the uniform width ratio $O(\sqrt{r/p})=O(p^{-1/40})$.
An edge tangent gives the length comparison.
The count concerns exponent lists and gives no lower bound for the number of different equations.

### Sources and remaining integral

I found no unresolved source or applicability issue for the passages used.
I verified the cited Str23 and Mil97 editions against the recorded hashes and checked the marked points, local parameters, derivative and dimension formula in the PDFs.
I used the cited audit evidence for the centered Jensen formula with circle zeros, the disk theorem and primitive products.
The rational curve calculations supply coordinate conventions and motivation, and the numerical observation in Bru15 serves only as a comparison.
I accepted the stated external results at their indicated scope without a fresh audit of their original proofs.

The bounds in (6) meet the necessary width condition of C954 (16).
The complement of $\Omega_p$ includes heights growing with $p$ as well as a fixed compact part.
Along increasing levels, vanishing of that complementary integral would give positive measures tending to zero by (3), (6) and (11).
I checked Den09 Theorem 14 for Laurent inputs and the maximum norm on relations.
For each fixed $F$ the shortest relation for $(1,j)$ has norm $j$, and the multiplicative measure has positive limit, so logarithms converge.
Avoiding finitely many exponent collisions and taking error below $m(F)/2$ separately for each $F$ preserves positivity and convergence.
Clearing a monomial preserves the full integral including the logarithm of the absolute leading coefficient.
The conditional transfer supplies no bound on the missing integral.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1013_v1.md#origin) | I checked the distinction between the two tests and the numerical comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1013_v1.md#statement) | I checked (1) through (6), the choices of level and representatives, the zero case and the quantifiers on the lists. |
| [Finding](#finding) | [Markings](../../claims/Yin_C_G1013_v1.md#charts) | I checked the group action, signs, orbit lengths, parameters and height coverage. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G1013_v1.md#products) | I checked convergence, the theta transformations, (7) and the limiting cusp values. |
| [Finding](#finding) | [Field degree](../../claims/Yin_C_G1013_v1.md#degree) | I checked local multiplicities, extension, evaluation and interpolation. |
| [Finding](#finding) | [Equation](../../claims/Yin_C_G1013_v1.md#integral) | I checked the integral local modules, multiplicities in (2), descent, primitivity and the kernel. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G1013_v1.md#fibers) | I checked Jensen, measurability, inversion of the marking, the normalization in (3) and symmetry. |
| [Finding](#finding) | [Order matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked the full residue norms, the two leading modes and the uniform singular values in (8) and (9). |
| [Finding](#finding) | [Widths](../../claims/Yin_C_G1013_v1.md#polygon) | I checked projected degrees, the difference body, the edge and perimeter factors and (11). |
| [Finding](#finding) | [Edge polynomials](../../claims/Yin_C_G1013_v1.md#edges) | I checked the inward coordinates, disk perturbation, compact lifting and vertex signs. |
| [Finding](#finding) | [Quadratic character](../../claims/Yin_C_G1013_v1.md#character) | I checked (12), order separation, the simple branch, the line count and degree one. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G1013_v1.md#arc) | I checked the lattice rounding, compact disk, positive arc, error in (13) and (5). |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G1013_v1.md#region) | I checked (14), exclusion at width one and both signs in the packing estimate (15). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1013_v1.md#cancel) | I checked the deletions, exact constraints, differences, count and the two analytic bounds in (6). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G1013_v1.md#selection) | I checked the slope count, volume exclusion, uniformity in (18), norm bounds and relative widths. |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G1013_v1.md#limits) | I checked the unresolved contribution and the separate specialization for each equation. |
| [Finding](#finding) | [C1012 v1 fibers](../../claims/Yin_C_G1012_v1.md#cost) | I compared the multiplicity and leading term conventions for the rational example. |
| [Finding](#finding) | [C1012 v1 coordinates](../../claims/Yin_C_G1012_v1.md#polygon) | I checked the unimodular substitution and the interpretation of projected degree. |
| [Finding](#finding) | [C1012 v2 coordinates](../../claims/Yin_C_G1012_v2.md#faces) | I checked the primitive edge variable and the choice of the minimizing face. |
| [Finding](#finding) | [C954 v1 Poisson means](../../claims/Yin_C_G0954_v1.md#smoothing) | I checked the reflected factors and the boundary limit used in averaging. |
| [Finding](#finding) | [C954 v1 comparison](../../claims/Yin_C_G0954_v1.md#comparison) | I checked the resultant and the passage from (7) to (8). |
| [Finding](#finding) | [C954 v1 radii](../../claims/Yin_C_G0954_v1.md#radii) | I checked the constrained derivative, density bound and dilation estimate. |
| [Finding](#finding) | [C954 v1 averages](../../claims/Yin_C_G0954_v1.md#averages) | I checked the reflected evaluations, the resultant cancellation and the constants. |
| [Finding](#finding) | [C954 v1 path](../../claims/Yin_C_G0954_v1.md#width) | I checked (14) and (15) for an irreducible integral Laurent polynomial with two-dimensional support and no parameters. |
| [Finding](#finding) | [C954 v1 face](../../claims/Yin_C_G0954_v1.md#face) | I checked the integral hypothesis and the uniform necessary condition in (16). |
| [Finding](#finding) | [R2437 v1](Yin_R_G2437_v1.md#finding) | I verified the reviewed body and the recorded coverage of (15) and (16). |
| [Finding](#finding) | [Bru15](../literature/Bru15/readme.md#cycle) | I checked the numerical status of the level thirteen observation on page 2 of version 2. |
| [Finding](#finding) | [Str23](../literature/Str23/readme.md#marked) | I checked the moduli convention and formulas (1.2) and (1.3) on pages 96 and 97. |
| [Finding](#finding) | [Str23 page 97](../../literature/pdf/Str23.pdf#page=3) | I checked the expansion criterion at infinity and the different notation in (1.4). |
| [Finding](#finding) | [Str23 page 104](../../literature/pdf/Str23.pdf#page=10) | I checked Remark 2.14 and (2.8) for the other marking. |
| [Finding](#finding) | [Mil97 charts](../literature/Mil97/Yin_U001.md#cusps) | I checked the effective quotient, fundamental region and cusp coordinates on pages 31 through 37. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the zero count and the cubic series on pages 42 and 44. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked compact constancy, valence, rationality and the scope of Proposition 1.16. |
| [Finding](#finding) | [Mil97 Riemann–Roch](../../literature/pdf/Mil97.pdf#page=21) | I checked Theorem 1.20 and Corollaries 1.21 and 1.22 on pages 21 and 22 for both divisors. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the attribution to Lemma III.6.11 and the direct prime reduction. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithmic integrability convention. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum and the leading coefficient term. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of the centered formula (1.2) including boundary zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary hypotheses and multiplicity convention of Corollary 7.44 in both applications. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 on page 12 of version 1 for the fixed Laurent polynomial and relation norm. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the logarithm and the unrestricted one-variable objective in the original question. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full integer polynomial normalization and the scope of the conditional implication. |
