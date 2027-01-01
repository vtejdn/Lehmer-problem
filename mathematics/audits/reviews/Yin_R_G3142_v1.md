---
author: Yin
---

# Independent review of the signed cubic cofactor and its companion fibers

## Finding

At 2027-01-01T02:56 UTC I found **no mathematical gap** in (1)–(6) or their stated consequences in [C1019 v6](../../claims/Yin_C_G1019_v6.md#statement) at the verification depth described below.
I reviewed all 314 lines of the working candidate at SHA-256 `5A0EA6D14F71EFD6B460BFF43BD410EDB3BA3AFD63B8386C5B1488EBDFA31B4B`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, the objective, the requested checks and the main agent's startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories withheld.
I then checked the applicable fixed decisions, review findings and local source evidence.
I used no development dialogue, drafts or author defenses.
This intermediate review makes no Task decision.

### Strict records and the two rows

The normalization is total natural logarithmic measure with the leading coefficient included.
After removing a monomial at zero, the centered Jensen formula adds the interior contributions to the logarithm of the absolute constant term.
Boundary zeros have integrable logarithms and contribute zero to this correction.
This gives the root sum in the statement and justifies subtraction for nonzero rational functions.

The coefficient bounds at measure at most $\log 2$ give finiteness in each bounded degree, so the degrees of shrinking records tend to infinity.
Strict decrease rules out a zero root and a factorization since some proper integer factor would have positive measure at most $\mu$.
The nonzero constant coefficient has modulus at most $e^\mu<2$ eventually, so the roots are units.
Irreducibility and $\mu>0$ exclude torsion.
Below the strict multiplicative threshold in Smy71 the polynomial is reciprocal, and inversion has no fixed root.
The symmetric Laurent polynomial $z^{-N}P$ expands in the integral basis $1,C_1,\ldots,C_N$ to give the monic trace $Q$.
For any power $j>0$, set $L=\mathbb Q(\alpha^j)$ and $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$.
Above each embedding of $L$ the images of $\alpha$ have one modulus, so the sum of the positive parts of their log moduli equals $\log^+|\tau\gamma|$ for that embedding $\tau$.
Thus the minimal polynomial of $\gamma$ has measure $\mu/[L:\mathbb Q(\gamma)]>0$, contradicting strict decrease if $L$ is proper.
This supplies distinct power images simultaneously for every positive exponent.

The inverse pairs of cubes give distinct $y_i=C_3(a_i)$, and each $r_i$ is nonzero by injectivity.
The two lists of trace moments through degree $N-1$ are integral by the definition of $\Lambda_3$.
Monic division of $\prod_i(Y-y_i)$ by each $Y-y_i$ expresses the coefficients of $D_3,E_3$ by triangular integral combinations of those moments.
In particular $D_3(y_i)=r_i\prod_{j\ne i}(y_i-y_j)\ne0$.
The factor $a_i-X$ gives the minus sign in $QT=E_3(C_3)-XD_3(C_3)$, and monic division by $Q$ gives integral $T$.
The two possible leading degrees are congruent to $0$ and $1$ modulo three, so cancellation at the top is impossible and $N\le d\le3N-2$.

The $D_3$ terms in $H$ have prefactor $z^{d+3}-z^{d-1}$ by $(1-z^2)x=z^{-1}-z^3$.
Consequently the residue classes for $d\equiv0,1$ are respectively $\{0,2\}$ and $\{0,1\}$, with $b=2,1$ in that order.
The extreme coefficients $a,-a$ ensure both rows occur.
Reversal in degree $D$ gives the negative of $H$, so the rows in (1) are unique and reversal uses the full padded degree $q$.

Write $e=\deg g$.
Since $g(0)\ne0$, its degree-$e$ reversal still has degree $e$ and divides both rows by reversing in degree $q$.
It divides $g$ in $\mathbb Z[w]$, and reversing twice forces the integer quotient to be a sign.
Thus $V=\pm w^{q-e}U(1/w)$ even when $V(0)=0$.
Gauss's lemma gives coprimality over $\mathbb Q$ after the division, and including content gives joint content one.
The disjoint supports make $H_\ast$ primitive of degree $D-3e$ with $A(0)=a_\ast\ne0$.
A common zero of two distinct rotations would annihilate both $A$ and $B$, impossible at zero and by coprimality at every other point.

For each $\alpha$, the other two traces over $y_s=x(\alpha^3)$ differ from $a_s=x(\alpha)$ since equality would give $\omega^i=1$ or $\alpha^2=\omega^{-i}$.
Thus the other two evaluations of $F$ are nonzero by the displayed value of $D_3(y_s)$.
The extra binomials cannot vanish there either.
Equation (7) gives $g(\alpha^3)\ne0$, so $P$ survives monic division and $U(\alpha^3)=\alpha^bV(\alpha^3)\ne0$.
This argument uses every embedding and allows signed and complex weights.

### Joint height and the surviving denominator

On the circle $|A|=|B|$ by reversal, and the cubic power map preserves probability measure.
The joint contents of $(U,V)$ and $(A,H_\ast)$ are one, since a common coefficient prime of the latter pair would divide $A,B$.
Their finite logarithms therefore vanish over $\mathbb Q$.
The first height is $m(U)$ and the second lies between $m(U)$ and $m(U)+\log 2$.
A bounded subsequence would give one fixed height ceiling in C904 v309 with numerator $A$, denominator $H_\ast$, field $\mathbb Q$ and one identity embedding.
No factor of $P$ cancels.
The nonzero integral Laurent multiple in (2) there has uniformly bounded length, and the nontorsion primitive divisor $P$ survives removal of all cyclotomic factors.
Part (3) then contradicts $\mu\to0^+$.
A failure of uniform divergence would itself select such a bounded subsequence of weights.

The difference of the two rotations has modulus $\sqrt3|A|$ and each rotation has modulus at most $2|A|$.
This gives the two constants $\sqrt3/2$ and $2$ for the maximum of either the pair or all three relative to $|A|$.
The lengths agree by reversal and dominate $e^{m(U)}$.
For the original pair the two complex embeddings give equal integrals by a rotation and interchange.
Multiplication by $g(z^3)$ adds $m(g)$ at infinity and adds $-\log\operatorname{cont}(g)$ in the normalized finite sum, since the rotated coefficients differ by roots of unity and $H_\ast$ is primitive.
Finally $F^\sharp=PT^\sharp$ and $m(1-z^2)=0$ give $m(H_\ast)=\mu+m(T^\sharp)-m(g)$ with $m(g)\ge0$.

### The signed Wronskian

The first term of $B$ has positive degree $J$ and $\partial A$ has zero constant term.
The coefficient of $z^J$ in $W$ is $J a_\ast[z^J]B$, a nonzero integer of absolute value at least $J$ after all common content has been removed.
Applying the constant term bound to $W/z^J$ gives the lower bound in (3).

For $G=A^3-B^3$ the three scalars $\omega^{ib}$ run through all cube roots of unity, so $m(G)=3m(H_\ast)$.
Expanding $A\partial G-3G\partial A$ leaves $-3AB^2\partial B+3B^3\partial A=-3B^2W$.
Thus $Z$ is nonzero and its logarithmic integral is
$$
m(Z)=\log 3+2m(B)-m(A)+m(W)-m(G)
     =\log 3+m(U)+m(W)-3m(H_\ast).
$$
Common factors in the rational expression cancel with equal logarithmic contributions.
The derivative estimate in C345 v902 applies to $G,A$ with bounds $3D,D$ respectively, including constant $A$ and roots on the circle.
Indeed the exterior and reflected interior sums have positive real part when nonempty, and their square roots are bounded in modulus by $\sqrt2$ times their real parts.
Taking means and then radial lower limits gives the absolute half-moment bound after division by the degree bound.
In $Z/D$ both normalized ratios have coefficient of modulus three.
Subadditivity of the square root and $\log u\le2\sqrt u$ now give $m(Z)\le\log D+O(1)$.
Solving for $m(W)$ gives the negative sign on $m(U)$ in (3).
For $m(T^\sharp)\le M$, exponentiation and $D\le6N-2$ yield $J\le e^{m(W)}\ll_M Ne^{-m(U)}=o(N)$ uniformly.

### Taylor agreement

The factor $g(z^3)$ is a unit at the origin over $\mathbb C$, so removing it preserves the full agreement condition.
Both reduced rotations have actual degree $n_\ast\in[2N,D]$ and constant $a_\ast$ with $0\le\log|a_\ast|\le m(H_\ast)$.
Reduction of the second block of shifted columns modulo the first polynomial leaves the triangular leading block and multiplication by the second polynomial in the quotient.
The successive root products give a triangular matrix for multiplication by $z$ with every root on the diagonal according to multiplicity.
This proves the claimed absolute resultant formula even at repeated roots.
The original determinant is nonzero in $\mathbb Z[\omega]$, so its squared modulus is a positive integer.
Scaling all $2n_\ast$ columns gives (10), and hence
$$
m(R_1)+m(R_2)+D^{-1}\log^-|\operatorname{Res}(R_1,R_2)|
\le 2m(H_\ast).
$$
The comparison in C345 v961 uses $(P,Q,A,B)=(R_1,R_2,L_1,L_2)$, degree ceiling $D$ and fraction $\delta/6$ since $p\ge\delta N\ge\delta D/6$.
All four constants are one, the first pair is coprime and exact agreement is allowed.
No degree restriction on the second pair enters.
On the bounded range the normalization subtracts at most $\mu+M$ from the diverging joint integral.
Thus the approximant height tends uniformly to infinity and its upper bound by the logarithm of the larger length gives the asserted infimum.

### Complete fibers and the remaining estimate

The $2N$ distinct powers $\alpha^b$ are nonzero, and (8) exhibits them as values of $U/V$ at points with nonzero denominator.
This proves nonconstancy and excludes a zero fiber polynomial.
Every embedding of $\mathbb Q(\alpha)$ extends to a splitting field containing all the fibers, permuting them with their root multiplicities.
In the absolute height the leading scalar cancels by the product formula, the finite Gauss norms multiply and both members of a complex pair count.
Consequently the sum of absolute root heights is invariant under conjugacy and equals the complete-fiber mean $M_f$ for each individual fiber.

The unit $\alpha$ has $h(\alpha)=\mu/(2N)$, and the place formula gives $h(\alpha^j)=j h(\alpha)$.
With $n=2N$ the parameter in C975 v5 is $\tau=(b\mu+\log(4N))/(2N)\to0$.
If some choices kept $M_f$ bounded, $\min(M_f,m(U))$ would meet the increasing threshold and the double exponential in (2) there would be bounded on that subsequence.
The resulting error $O(\sqrt{\tau\log(2/\tau)})$ tends to zero, contradicting divergence of $m(U)$.
Removing precisely one occurrence of $\alpha^3$ subtracts $3\mu/(2N)$, also when the root is repeated.
This proves (6) uniformly over all roots and weights without the cost ceiling.

The comparison results in the final section have different field and normalization hypotheses.
The radial error grows at fixed discrepancy order as the radius approaches one, and absorption through rank $B_k$ needs the error times $B_k+1$ to be sufficiently small.
A fixed cost ceiling gives no such convergence, and division by $a_\ast$ can lose integrality.
The three cube roots alone give $\tau=\log(6)/3$.
A lower bound $\log N-O_M(1)$ for $m(W)$ would contradict (4) on any bounded-cost subsequence, forcing divergence of the attained signed minimum.
The existing positive gap in C1019 v4 already excludes costs tending to zero along shrinking records.
The proposed Wronskian lower bound, the supply of bounded-cost weights and the divergence of $\ell(T^\sharp)$ and $\eta(Q)$ remain open here.

### Evidence and limits

I checked the selected proved decisions at the cited versions and compared the mathematical bodies through one final line feed with the digests of the applicable findings.
In particular C904 v309 matches R2861, C345 v1004 matches R2347, C345 v961 matches both R2167 and R2168, and C975 v5 matches R2648.
The current C917 v87 body differs in digest from the working input of R1628.
I checked the actual-degree product directly in its current arithmetic section, against JT26 and by the determinant argument above.
I used R1628 for comparison only.
The C978 v7 body matches both the extraction required in R2671 and the accepted review R2670, including the simultaneous substitutions.

I accept the denominator gap at the scope of R2861 and R2347.
In C904 v309 only the passage from a bounded-length multiple to the gap uses ND26, Hexagon 2612.05226v1, Theorem A, first assertion over $\mathbb Q$.
It applies to each fixed irreducible Laurent parent free of torsion factors, permits nonprimitive columns and removes torsion after specialization.
The length bound gives finitely many coefficient lists and the descent handles exceptional relations.
Dob06 applies to the whole short binomial multiple with the same measure as the divisor.
The conditional assembly in ND26 U005 uses the separately checked arithmetic, discriminant and covering inputs, including C940 v1 for the closed-disc step.
I matched the five ND26 unit digests to their respective section reviews and checked the limits of their assembly in R2347.

Ser26 U001 matches the digest in R2334.
The two intermediate Witt declarations at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` use two rounds and depth two with width at most 32.
For $Y=R^{32}$ the same chain chosen before the tests of weight at most $Y^2p$ supplies decay in the first round and vanishing in the second at a prime $p$ above the cutoff.
The reported solution export reaches both intermediate declarations from the configured targets and records the three permitted axioms with no `sorryAx`.
J218 checks reference paths and declaration data without type checking.
Acceptance relies on the reported external build and kernel checks, export fidelity and correspondence with the pinned source at the scope inspected in R2334.
I used the local source records and applicable findings, without reopening original publications, repeating all upstream proofs, compiling Lean, rerunning the export traversal or performing a kernel check.
I found no unresolved source issue affecting these uses at this depth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cubic question](../../claims/Yin_C_G1019_v6.md#origin) | I checked how the rotation question leads to the two rows and the conditional restrictions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1019_v6.md#statement) | I checked all hypotheses, the lattice, the normalizations and the uniform quantifiers in (1)–(6). |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G1019_v6.md#rows) | I checked the residue classes, padding, integral gcd, rotated coprimality and survival at every root in (7)–(8). |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1019_v6.md#height) | I checked the finite and complex terms, the denominator contradiction, the lengths and the exact measure subtraction. |
| [Finding](#finding) | [Signed Wronskian](../../claims/Yin_C_G1019_v6.md#wronskian) | I checked the initial integer coefficient, the sign and multiplicity in (9), the logarithmic integral and both bounds. |
| [Finding](#finding) | [Taylor comparison](../../claims/Yin_C_G1019_v6.md#taylor) | I checked agreement, the determinant with repeated roots, the normalization loss in (10), the degree fraction and the infimum. |
| [Finding](#finding) | [Companion fibers](../../claims/Yin_C_G1019_v6.md#fibers) | I checked all conjugate targets, the complete mean, the small parameter, the threshold and the single removed root. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1019_v6.md#scope) | I checked the three comparisons, the proposed lower bound and both subsequence implications for signed weights. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the Haar probability and natural logarithm in the first arXiv version, §1, pp. 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient after removing the monomial. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) and the boundary-zero argument on pp. 3–4 of the TIFR electronic edition. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I used §2, p. 4 of arXiv version 5 for absolute height, local degrees and the factor of $2N$. |
| [Finding](#finding) | [C975 v2](../../claims/Yin_C_G0975_v2.md#height) | I checked the finite Gauss terms and the product formula for the sum of root heights with multiplicities. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the preceding-degree comparison, the unit reduction, reciprocity and the norm descent for every power. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed p. 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 coverage](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pp. 169–175 and the unused endpoint qualification. |
| [Finding](#finding) | [C1019 v1](../../claims/Yin_C_G1019_v1.md#records) | I used the symmetric expansion giving the integral monic trace on the record tail. |
| [Finding](#finding) | [C1019 v4](../../claims/Yin_C_G1019_v4.md#statement) | I checked the cubic specialization of (1)–(2) and the first gap in (3) at its stated scope. |
| [Finding](#finding) | [Integral representation](../../claims/Yin_C_G1019_v4.md#representation) | I checked distinct nodes, trace integrality, nonvanishing, interpolation values and monic division. |
| [Finding](#finding) | [Rotation relation](../../claims/Yin_C_G1019_v4.md#rotation) | I checked (9), the binomial factors and the three-line argument when the leading coefficient is a unit. |
| [Finding](#finding) | [Signed minimum](../../claims/Yin_C_G1019_v4.md#finite) | I checked the full lattice and attainment by the finite degree and length bounds. |
| [Finding](#finding) | [Signed upper estimate](../../claims/Yin_C_G1019_v4.md#scope) | I checked why vanishing cost on a subsequence of every shrinking sequence would suffice. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I used Lemma III.6.11 on pp. 162–163 for content, primitivity and passage to rational factors. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the uncancelled joint height in (1) and the uniform presentation in (2)–(3) used by the denominator theorem. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked (1)–(3) with one rational denominator and a primitive divisor of positive measure. |
| [Finding](#finding) | [Divisor step](../../claims/Yin_C_G0904_v309.md#descent) | I checked integral descent and removal of the full torsion part before applying the length theorem. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I checked the independent coverage of the denominator implication and the inherited verification depth of (3). |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I used (2) for the primitive nontorsion divisor of a nonzero Laurent multiple of bounded length. |
| [Finding](#finding) | [Factorization input](../../claims/Yin_C_G0345_v1004.md#source) | I checked the precise scope of (4), the field, column quantifiers and assembled source evidence. |
| [Finding](#finding) | [Measure of the multiple](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the zero cost of each binomial and the use of the whole multiple in one variable. |
| [Finding](#finding) | [Dob06 U001](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked the positive logarithmic bound obtained from Theorem 1 for the collected term count. |
| [Finding](#finding) | [R2347 v1](Yin_R_G2347_v1.md#finding) | I checked the scope of the divisor theorem and the assembly of the section reviews for Theorem A. |
| [Finding](#finding) | [ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the first assertion on p. 2 of Hexagon 2612.05226v1 over the rationals, including removal after evaluation. |
| [Finding](#finding) | [Inputs to §7](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I checked which earlier arithmetic and covering results the conditional final argument requires. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I checked the conditional scope of the deduction in §7 and its direct inputs. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the scope of the asymmetric estimate and the alternative covering bound used in §2. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the scope of the single-orbit conclusion with the supplied closed-disc argument. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the disc exhaustion for (3.11) including zero local error. |
| [Finding](#finding) | [R2336 v1](Yin_R_G2336_v1.md#finding) | I checked coverage of the local replacement at its coefficient and value hypotheses. |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I checked the recorded coverage of (4.4) and the orbit comparison in §4. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I checked the coverage of the geometric and simultaneous cover inputs in §§5–6. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#ser26-u001) | I checked the precise two-step specialization used on pp. 8–9 of ND26. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I compared the declaration names, file locators and commit recorded in the source evidence. |
| [Finding](#finding) | [Range](../literature/Ser26/Yin_U001.md#parameters) | I checked the two rounds, depth, width and discriminant term in the stated substitution. |
| [Finding](#finding) | [Charts](../literature/Ser26/Yin_U001.md#charts) | I checked the inverted coordinate, integral sizes and local multiplier conditions in the translation. |
| [Finding](#finding) | [Witt chain](../literature/Ser26/Yin_U001.md#chain) | I checked the order of the chain and the tests, their weights and the two conclusions used. |
| [Finding](#finding) | [External verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build, solution checks, permitted axioms and limits on source correspondence. |
| [Finding](#finding) | [Sut26b report](../literature/Sut26b/readme.md#edition) | I distinguished the reported solution export from the separate whole-environment checks. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the reported solution digest, declaration identifiers and reference paths with R2334. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the independent transcription review and its limits on the intermediate declarations and kernel evidence. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked (5) with the Euler derivative for arbitrary degree ceilings, including constants and boundary roots. |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#arithmetic) | I checked the current absolute product formula with the actual degrees of both polynomials. |
| [Finding](#finding) | [R1628 v1](Yin_R_G1628_v1.md#finding) | I compared the earlier scope and digest without relying on equality of the current text. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the product convention in §2 of the first arXiv version with repeated roots and leading factors. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#statement) | I used (1) for the complex coprime normalized pair and arbitrary normalized approximants, including equality. |
| [Finding](#finding) | [R2167 v1](Yin_R_G2167_v1.md#finding) | I checked coverage of the resultant term, variable radius and absorption in the complex estimate. |
| [Finding](#finding) | [R2168 v1](Yin_R_G2168_v1.md#finding) | I checked coverage of both denominators, unrestricted approximant degrees and the fixed fraction. |
| [Finding](#finding) | [C975 v5](../../claims/Yin_C_G0975_v5.md#statement) | I checked (2) with the minimum of the two heights and all $2N$ targets, and compared the three fixed targets. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked the accepted statement of Theorem 2.1 for the pure imaginary frequencies in the fiber estimate. |
| [Finding](#finding) | [R2648 v1](Yin_R_G2648_v1.md#finding) | I checked coverage of the complete mean, threshold, common factors and uniformity in the field and map. |
| [Finding](#finding) | [C972 v7](../../claims/Yin_C_G0972_v7.md#statement) | I compared the gap for sums of root heights under an absolute field degree bound. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked the integral normalization, relative degree bound and maximum of summed measures over embeddings. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked the normalized division and the nontorsion zero that survives in the cubic application. |
| [Finding](#finding) | [R2671 v1](Yin_R_G2671_v1.md#finding) | I checked the qualification concerning the exact later extraction in C978 v7. |
| [Finding](#finding) | [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) | I matched the required strict increase of rank to the accepted extraction. |
| [Finding](#finding) | [Simultaneous substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the stated uniformity after the old shifts and for all allowed twists. |
| [Finding](#finding) | [R2670 v1](Yin_R_G2670_v1.md#finding) | I checked the matching reviewed version and coverage of the rank increase and simultaneous substitutions. |
| [Finding](#finding) | [C972 v2](../../claims/Yin_C_G0972_v2.md#statement) | I checked the radial error in (1) at fixed finite discrepancy order under the comparison hypotheses. |
| [Finding](#finding) | [C978 v5 directions](../../claims/Yin_C_G0978_v5.md#triples) | I checked the uniform vanishing hypothesis over embeddings for the three directions. |
| [Finding](#finding) | [C978 v5 coefficients](../../claims/Yin_C_G0978_v5.md#ordered) | I checked the error multiplying the coefficient sum in (6) at fixed rank. |
| [Finding](#finding) | [C972 v1](../../claims/Yin_C_G0972_v1.md#doubling) | I checked the order of choices and the rank-dependent smallness required for absorption. |
